import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon
from preview_widget import PreviewWidget
from control_panel import ControlPanel
from screen_recorder import ScreenRecorder
from audio_recorder import AudioRecorder
from permissions import request_permissions

class VideoRecorderApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Screen Recorder")
        self.setMinimumSize(1200, 800)
        
        # Check screen / audio access
        self.screen_permission, self.audio_permission = request_permissions()
        if not (self.screen_permission or self.audio_permission):
            QMessageBox.critical(
                self,
                "Permission error",
                "Could not access the screen or any audio device. The application will close."
            )
            sys.exit(1)
        
        # Création des composants
        self.screen_recorder = ScreenRecorder()
        self.audio_recorder = AudioRecorder()
        self.preview_widget = PreviewWidget()
        self.control_panel = ControlPanel(self.screen_recorder, self.audio_recorder)
        
        # Connexion des signaux
        self.screen_recorder.frame_ready.connect(self.preview_widget.set_frame)
        
        self.init_ui()
        
    def init_ui(self):
        # Création du widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        main_layout = QHBoxLayout(central_widget)
        
        # Ajout des widgets
        main_layout.addWidget(self.preview_widget)
        main_layout.addWidget(self.control_panel)
        
        # Connexion des signaux du panneau de contrôle
        self.control_panel.record_button.clicked.connect(self.toggle_recording)
        
        # Mise à jour de l'interface selon les permissions
        if not self.audio_permission:
            self.control_panel.audio_check.setEnabled(False)
            self.control_panel.audio_check.setChecked(False)
            self.control_panel.audio_check.setToolTip("No audio input available")
        
    def toggle_recording(self):
        panel = self.control_panel
        if not self.screen_recorder.recording:
            if not self.screen_permission:
                QMessageBox.warning(self, "Missing permission",
                                    "Screen capture is not available. Please check your permissions.")
                return
            record_audio = panel.audio_check.isChecked()
            if record_audio and not self.audio_permission:
                QMessageBox.warning(self, "Missing permission",
                                    "Audio recording is not available. Please check your permissions.")
                return

            panel.apply_settings()
            video_path, audio_path = panel.new_output_paths()
            self.recording_audio = record_audio
            self.last_files = [video_path] + ([audio_path] if record_audio else [])

            self.preview_widget.start_preview()
            self.screen_recorder.start_recording(video_path)
            if record_audio:
                self.audio_recorder.start_recording(audio_path)
            panel.set_recording(True)
        else:
            self.preview_widget.stop_preview()
            self.screen_recorder.stop_recording()
            if self.recording_audio:
                self.audio_recorder.stop_recording()
            panel.set_recording(False)
            panel.status_label.setText("Saved:\n" + "\n".join(self.last_files))

    def closeEvent(self, event):
        if self.screen_recorder.recording:
            self.toggle_recording()
        super().closeEvent(event)

def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')  # same look on every OS
    
    # Configuration du style
    app.setStyleSheet("""
        QMainWindow {
            background-color: #1e1e1e;
        }
        QPushButton {
            background-color: #2c2c2c;
            color: white;
            border: none;
            padding: 8px;
            border-radius: 4px;
        }
        QPushButton:hover {
            background-color: #3c3c3c;
        }
        QPushButton:pressed {
            background-color: #4c4c4c;
        }
        QGroupBox {
            color: white;
            border: 1px solid #3c3c3c;
            border-radius: 4px;
            margin-top: 10px;
            padding-top: 10px;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px;
        }
        QLabel {
            color: white;
        }
        QComboBox {
            background-color: #2c2c2c;
            color: white;
            border: 1px solid #3c3c3c;
            border-radius: 4px;
            padding: 5px;
        }
        QSpinBox {
            background-color: #2c2c2c;
            color: white;
            border: 1px solid #3c3c3c;
            border-radius: 4px;
            padding: 5px;
        }
        QCheckBox {
            color: white;
        }
        QPushButton:disabled {
            background-color: #1a1a1a;
            color: #666666;
        }
        QComboBox:disabled {
            background-color: #1a1a1a;
            color: #666666;
        }
        QCheckBox:disabled {
            color: #666666;
        }
    """)
    
    window = VideoRecorderApp()
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main() 