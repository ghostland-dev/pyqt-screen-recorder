import os
from PyQt6.QtWidgets import QMessageBox
import sys

def check_screen_permission():
    """Check that screen capture should work (only Linux needs xdg-desktop-portal)."""
    if not sys.platform.startswith("linux"):
        return True
    xdg_paths = [
        '/usr/libexec/xdg-desktop-portal',
        '/usr/lib/xdg-desktop-portal/xdg-desktop-portal'
    ]
    
    if not any(os.path.exists(path) for path in xdg_paths):
        QMessageBox.warning(
            None,
            "Warning",
            "xdg-desktop-portal was not found. Screen capture may not work correctly."
        )
        return False
    return True

def check_audio_permission():
    """Check that at least one audio input device is available."""
    try:
        import sounddevice as sd
        devices = sd.query_devices()
        if not any(device['max_input_channels'] > 0 for device in devices):
            raise RuntimeError("No audio input device found")
        return True
    except Exception as e:
        QMessageBox.warning(
            None,
            "Warning",
            f"Could not access audio devices: {e}"
        )
        return False

def request_permissions():
    """
    Check the permissions the app needs.
    Returns a tuple (screen_permission, audio_permission).
    """
    screen_ok = check_screen_permission()
    audio_ok = check_audio_permission()
    
    if not (screen_ok or audio_ok):
        QMessageBox.critical(
            None,
            "Error",
            "No permission could be obtained. The application cannot work correctly."
        )
    
    return screen_ok, audio_ok 