from PyQt6.QtWidgets import QWidget, QLabel
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QImage, QPixmap
import numpy as np
import cv2

class PreviewWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()
        
    def init_ui(self):
        self.setStyleSheet("background-color: #2c2c2c;")
        
        # Label pour afficher l'image
        self.preview_label = QLabel(self)
        self.preview_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.preview_label.setMinimumSize(640, 480)
        
        # Timer pour la mise à jour de la prévisualisation
        self.update_timer = QTimer(self)
        self.update_timer.timeout.connect(self.update_preview)
        
    def update_preview(self):
        if hasattr(self, 'current_frame'):
            # Conversion de l'image OpenCV en QImage
            height, width, channel = self.current_frame.shape
            bytes_per_line = 3 * width
            q_image = QImage(
                self.current_frame.data,
                width,
                height,
                bytes_per_line,
                QImage.Format.Format_RGB888
            )
            
            # Mise à l'échelle de l'image pour s'adapter au label
            scaled_pixmap = QPixmap.fromImage(q_image).scaled(
                self.preview_label.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
            
            self.preview_label.setPixmap(scaled_pixmap)
            
    def set_frame(self, frame):
        # Conversion BGR vers RGB
        self.current_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
    def start_preview(self):
        self.update_timer.start(30)  # Mise à jour toutes les 30ms
        
    def stop_preview(self):
        self.update_timer.stop()
        self.preview_label.clear()
        
    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.preview_label.setGeometry(0, 0, self.width(), self.height()) 