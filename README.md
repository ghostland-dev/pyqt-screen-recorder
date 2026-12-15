# PyQt Screen Recorder

A cross-platform **desktop screen recorder** written in Python. It shows a live preview, lets you pick the screen and the microphone, and records the video with **OpenCV** and the audio with **sounddevice**.

[![Try it in your browser](https://img.shields.io/badge/Live%20demo-GitHub%20Pages-2ea44f?logo=githubpages&logoColor=white)](https://ghostland-dev.github.io/pyqt-screen-recorder/)
[![Download](https://img.shields.io/github/v/release/ghostland-dev/pyqt-screen-recorder?label=Download&logo=github)](https://github.com/ghostland-dev/pyqt-screen-recorder/releases/latest)
[![Showcase](https://img.shields.io/badge/All%20projects-GitHub%20Pages-blue)](https://ghostland-dev.github.io/opencv-projects/)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB)
![Platforms](https://img.shields.io/badge/Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)
![License](https://img.shields.io/badge/license-MIT-green)

![Screen Recorder window](docs/screenshot.png)
[![Author](https://img.shields.io/badge/Author-Ismail%20Mouyahada-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ismail-mouyahada)

---

## Try it

**Try it in your browser first:** [ghostland-dev.github.io/pyqt-screen-recorder](https://ghostland-dev.github.io/pyqt-screen-recorder/) has a browser version (screen + microphone, 3-2-1 countdown, live preview, save as WebM) built on `getDisplayMedia` and `MediaRecorder`. Nothing leaves your computer. The same page picks the right desktop build for your OS.

**Download a build** (no Python needed): get the archive for your OS from the [latest release](https://github.com/ghostland-dev/pyqt-screen-recorder/releases/latest), unzip it and run `ScreenRecorder`.

| OS | File | Notes |
|---|---|---|
| Windows | `ScreenRecorder-windows.zip` | SmartScreen may warn because the app is not signed: *More info → Run anyway* |
| macOS | `ScreenRecorder-macos.zip` | Right-click → *Open* the first time. Allow *Screen Recording* and *Microphone* in *System Settings → Privacy & Security* |
| Linux | `ScreenRecorder-linux.tar.gz` | Needs an X11 session (see Limitations) |

**Run from source:**

```bash
git clone https://github.com/ghostland-dev/pyqt-screen-recorder.git
cd pyqt-screen-recorder
python -m venv venv && source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

On Linux you may also need `sudo apt install libportaudio2 libxcb-cursor0`.

## Usage

1. Pick the **screen** (with its resolution), the **audio input** and the **FPS** (15 by default).
2. Tick or untick **Record audio**.
3. Click **Start recording**. The left panel shows a live preview.
4. Click **Stop recording**. The files go to `~/Videos/ScreenRecorder/`:
   - `recording_<date>_<time>.mp4`: the video (MPEG-4)
   - `recording_<date>_<time>.wav`: the audio (16-bit PCM), when audio is on

To merge them into a single file:

```bash
ffmpeg -i recording_X.mp4 -i recording_X.wav -c:v copy -c:a aac recording_X_final.mp4
```

## How it works

| File | Role |
|---|---|
| `main.py` | Main window (PyQt6), dark theme, start/stop logic |
| `control_panel.py` | Screen, audio device and FPS pickers, output file names |
| `screen_recorder.py` | Captures the monitor with `mss` in a background thread, converts BGRA→BGR with OpenCV and writes the frames with `cv2.VideoWriter` at a steady frame rate |
| `audio_recorder.py` | Records the microphone with `sounddevice` (int16) and saves a WAV file |
| `preview_widget.py` | Shows the latest frame in a `QLabel`, refreshed every 30 ms |
| `permissions.py` | Checks screen and audio access before starting |
| `video_editor.py` | Helpers built on MoviePy (text overlay, effects, export), not wired into the UI yet |

The capture threads send frames to the UI through Qt signals, so the interface stays responsive while recording.

## Limitations

- **Linux Wayland:** `mss` captures through X11. On a Wayland session (the default on recent Ubuntu/Fedora) native Wayland windows can come out black. Log in with *Ubuntu on Xorg* for full captures.
- Video and audio are saved as two files (see the `ffmpeg` command above).
- No system/desktop audio capture yet, only input devices.

## Building the executables

`.github/workflows/release.yml` builds the app with **PyInstaller** on Windows, macOS and Linux. Push a tag to publish a release:

```bash
git tag v1.0.0 && git push origin v1.0.0
```

Local build: `pip install pyinstaller && pyinstaller --windowed --name ScreenRecorder main.py`.

## Tech stack

Python · PyQt6 · OpenCV · mss · sounddevice · NumPy · MoviePy · PyInstaller · GitHub Actions

## License

[MIT](LICENSE)

---

## Author

**Ismail Mouyahada**, software engineer and DevOps engineer: CI/CD, Kubernetes, cloud platforms and open-source security tools. Open to DevOps, platform engineering and software roles.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-ismail--mouyahada-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ismail-mouyahada)
[![GitHub](https://img.shields.io/badge/GitHub-ghostland--dev-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/ghostland-dev)
[![Website](https://img.shields.io/badge/Website-ismail--mouyahada.com-111111?style=for-the-badge&logo=googlechrome&logoColor=white)](https://www.ismail-mouyahada.com)
