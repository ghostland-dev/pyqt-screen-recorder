import os
from datetime import datetime

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QComboBox, QSpinBox, QCheckBox)

OUTPUT_DIR = os.path.join(os.path.expanduser("~"), "Videos", "ScreenRecorder")


class ControlPanel(QWidget):
    """Settings column: screen, audio device, FPS and the record button."""

    def __init__(self, screen_recorder, audio_recorder):
        super().__init__()
        self.screen_recorder = screen_recorder
        self.audio_recorder = audio_recorder
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()

        screen_layout = QHBoxLayout()
        screen_layout.addWidget(QLabel("Screen:"))
        self.screen_combo = QComboBox()
        self.update_screen_list()
        screen_layout.addWidget(self.screen_combo)
        layout.addLayout(screen_layout)

        audio_layout = QHBoxLayout()
        audio_layout.addWidget(QLabel("Audio:"))
        self.audio_combo = QComboBox()
        self.update_audio_devices()
        audio_layout.addWidget(self.audio_combo)
        layout.addLayout(audio_layout)

        fps_layout = QHBoxLayout()
        fps_layout.addWidget(QLabel("FPS:"))
        self.fps_spin = QSpinBox()
        self.fps_spin.setRange(1, 60)
        self.fps_spin.setValue(self.screen_recorder.fps)
        fps_layout.addWidget(self.fps_spin)
        layout.addLayout(fps_layout)

        self.audio_check = QCheckBox("Record audio")
        self.audio_check.setChecked(bool(self.audio_combo.count()))
        layout.addWidget(self.audio_check)

        self.record_button = QPushButton("Start recording")
        layout.addWidget(self.record_button)

        self.status_label = QLabel(f"Files are saved to:\n{OUTPUT_DIR}")
        self.status_label.setWordWrap(True)
        layout.addWidget(self.status_label)

        layout.addStretch()
        self.setLayout(layout)

    def update_screen_list(self):
        self.screen_combo.clear()
        for i, m in enumerate(self.screen_recorder.get_available_monitors()):
            self.screen_combo.addItem(f"Screen {i + 1} ({m.width}x{m.height})", i)

    def update_audio_devices(self):
        self.audio_combo.clear()
        for device in self.audio_recorder.get_available_devices():
            self.audio_combo.addItem(device['name'], device['index'])

    def apply_settings(self):
        """Push the selected screen, FPS and audio device to the recorders."""
        self.screen_recorder.set_monitor(self.screen_combo.currentData() or 0)
        self.screen_recorder.set_fps(self.fps_spin.value())
        if self.audio_combo.count():
            self.audio_recorder.set_device(self.audio_combo.currentData())

    def new_output_paths(self):
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        base = os.path.join(OUTPUT_DIR, f"recording_{stamp}")
        return base + ".mp4", base + ".wav"

    def set_recording(self, recording):
        self.record_button.setText("Stop recording" if recording else "Start recording")
        for w in (self.screen_combo, self.audio_combo, self.fps_spin, self.audio_check):
            w.setEnabled(not recording)
