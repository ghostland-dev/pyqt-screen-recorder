import sounddevice as sd
import numpy as np
import wave
import threading
import time
from PyQt6.QtCore import QObject, pyqtSignal

class AudioRecorder(QObject):
    recording_finished = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.recording = False
        self.thread = None
        self.chunk = 1024
        self.channels = 2
        self.rate = 44100
        self.frames = []
        self.device_index = None
        
    def start_recording(self, output_file="output.wav"):
        if self.recording:
            return
            
        self.recording = True
        self.frames = []
        self.thread = threading.Thread(
            target=self._record_audio,
            args=(output_file,)
        )
        self.thread.start()
        
    def stop_recording(self):
        self.recording = False
        if self.thread:
            self.thread.join()
            self.recording_finished.emit()
            
    def _record_audio(self, output_file):
        def callback(indata, frames, time, status):
            if status:
                print(f"Audio status: {status}")
            if self.recording:
                self.frames.append(indata.copy())
                
        try:
            with sd.InputStream(
                device=self.device_index,
                channels=self.channels,
                dtype='int16',  # matches the 16-bit WAV written below
                samplerate=self.rate,
                callback=callback,
                blocksize=self.chunk
            ):
                while self.recording:
                    time.sleep(0.1)
                    
        except Exception as e:
            print(f"Audio recording error: {e}")
            return
            
        # Sauvegarde du fichier audio
        try:
            if not self.frames:
                return
            with wave.open(output_file, 'wb') as wf:
                wf.setnchannels(self.channels)
                wf.setsampwidth(2)  # 16-bit audio
                wf.setframerate(self.rate)
                wf.writeframes(np.concatenate(self.frames).tobytes())
        except Exception as e:
            print(f"Could not save the audio file: {e}")
            
    def get_available_devices(self):
        devices = []
        try:
            hostapis = sd.query_hostapis()
            for hostapi in hostapis:
                for device_id in hostapi['devices']:
                    device_info = sd.query_devices(device_id)
                    if device_info['max_input_channels'] > 0:
                        devices.append({
                            'index': device_id,
                            'name': device_info['name'],
                            'channels': device_info['max_input_channels']
                        })
        except Exception as e:
            print(f"Could not list audio devices: {e}")
        return devices
        
    def set_device(self, device_index):
        try:
            device_info = sd.query_devices(device_index)
            if device_info['max_input_channels'] > 0:
                self.device_index = device_index
                self.channels = min(self.channels, device_info['max_input_channels'])
        except Exception as e:
            print(f"Could not select the audio device: {e}")
            
    def set_channels(self, channels):
        self.channels = max(1, min(2, channels))  # Mono ou stéréo
        
    def set_sample_rate(self, rate):
        self.rate = rate 