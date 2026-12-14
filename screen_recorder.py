import threading
import time

import cv2
import mss
import numpy as np
from PyQt6.QtCore import QObject, pyqtSignal
from screeninfo import get_monitors


class ScreenRecorder(QObject):
    """Grabs one monitor with mss and writes the frames to an MP4 with OpenCV."""

    frame_ready = pyqtSignal(np.ndarray)
    recording_finished = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.recording = False
        self.thread = None
        self.fps = 15
        self.monitor = get_monitors()[0]  # first monitor by default

    def start_recording(self, output_file="output.mp4"):
        if self.recording:
            return
        self.recording = True
        self.thread = threading.Thread(target=self._record_screen, args=(output_file,), daemon=True)
        self.thread.start()

    def stop_recording(self):
        self.recording = False
        if self.thread:
            self.thread.join()
            self.recording_finished.emit()

    def _record_screen(self, output_file):
        m = self.monitor
        region = {"left": m.x, "top": m.y, "width": m.width, "height": m.height}
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_file, fourcc, self.fps, (m.width, m.height))
        frame_time = 1 / self.fps
        try:
            with mss.mss() as sct:
                next_frame = time.perf_counter()
                while self.recording:
                    frame = cv2.cvtColor(np.array(sct.grab(region)), cv2.COLOR_BGRA2BGR)
                    self.frame_ready.emit(frame)
                    out.write(frame)
                    # Keep a steady frame rate so the video plays at real speed.
                    next_frame += frame_time
                    delay = next_frame - time.perf_counter()
                    if delay > 0:
                        time.sleep(delay)
                    else:
                        next_frame = time.perf_counter()
        finally:
            out.release()

    def get_available_monitors(self):
        return get_monitors()

    def set_monitor(self, monitor_index):
        monitors = self.get_available_monitors()
        if 0 <= monitor_index < len(monitors):
            self.monitor = monitors[monitor_index]

    def set_fps(self, fps):
        self.fps = max(1, min(60, fps))
