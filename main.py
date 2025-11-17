# Converted from main.cpp (C++) to Python.
# GUI application that displays Avatar and drives mouth movement via microphone input.
# Requires: Pillow, PySide6, numpy, (pyaudio optional)

import platform
import time
import sys
from typing import Optional, Any
from PySide6.QtWidgets import QApplication, QLabel
from PySide6.QtCore import QTimer, Qt
from PySide6.QtGui import QImage, QPixmap
from PIL import Image
import numpy as np

# try to import pyaudio for microphone input
try:
    import pyaudio
    import struct
    _PYAUDIO_AVAILABLE = True
except Exception as e:
    _PYAUDIO_AVAILABLE = False
    print(f"Warning: pyaudio not available: {e}. Install with: pip install pyaudio")

# Global audio stream
_audio_stream = None
_audio_instance = None

# Import avatar classes (assumes you've already converted the C++ avatar code to Python)
try:
    from avatar import Avatar
    from color_palette import ColorPalette, COLOR_PRIMARY, COLOR_BACKGROUND
except Exception:
    Avatar = None
    ColorPalette = None
    COLOR_PRIMARY = "primary"
    COLOR_BACKGROUND = "background"


def init_audio_stream():
    """Initialize the audio stream for microphone input."""
    global _audio_stream, _audio_instance
    
    if not _PYAUDIO_AVAILABLE:
        return False
    
    try:
        _audio_instance = pyaudio.PyAudio()
        _audio_stream = _audio_instance.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=16000,
            input=True,
            frames_per_buffer=1024
        )
        print("Audio stream initialized successfully!")
        return True
    except Exception as e:
        print(f"Error initializing audio stream: {e}")
        return False

def close_audio_stream():
    """Close the audio stream."""
    global _audio_stream, _audio_instance
    
    if _audio_stream:
        _audio_stream.stop_stream()
        _audio_stream.close()
        _audio_stream = None
    if _audio_instance:
        _audio_instance.terminate()
        _audio_instance = None

def get_volume_level() -> float:
    """
    Return the current microphone input level as float in range [0.0, 1.0].
    Uses PyAudio to read microphone input and calculate RMS volume.
    """
    global _audio_stream
    
    if not _PYAUDIO_AVAILABLE or _audio_stream is None:
        return 0.0

    try:
        # Read audio data
        data = _audio_stream.read(1024, exception_on_overflow=False)
        
        # Convert byte data to integers
        values = struct.unpack('h' * 1024, data)
        
        # Calculate RMS (Root Mean Square) volume
        rms = 0
        for value in values:
            rms += value * value
        rms = (rms / len(values)) ** 0.5
        
        # Normalize to 0.0-1.0 range (32768 is max value for 16-bit audio)
        normalized = rms / 32768.0
        
        return max(0.0, min(1.0, float(normalized)))
        
    except Exception:
        # On any errors, return 0.0
        return 0.0


# Minimal compatibility with the original setup/loop structure
def setup(avatar_inst: Optional[Any]):
    """
    Prepare avatar (set color palette and initialize).
    """
    if avatar_inst is None:
        print("Avatar class not available. Exiting.")
        return

    # create and set a simple color palette (map to what Python ColorPalette uses)
    try:
        cp = ColorPalette()
        cp.set(COLOR_PRIMARY, (255, 255, 255))  # white
        cp.set(COLOR_BACKGROUND, (0, 0, 0))     # black
        avatar_inst.setColorPalette(cp)
    except Exception:
        # if ColorPalette is not present or API differs, ignore
        pass

    # Start avatar's internal loops if present
    if hasattr(avatar_inst, "start") and callable(getattr(avatar_inst, "start")):
        try:
            avatar_inst.start(8)
        except TypeError:
            try:
                avatar_inst.start()
            except Exception:
                pass
    elif hasattr(avatar_inst, "init") and callable(getattr(avatar_inst, "init")):
        try:
            avatar_inst.init(8)
        except Exception:
            pass


def loop(avatar_inst: Optional[Any], poll_interval: float = 0.1):
    """
    Periodically poll microphone level and update avatar mouth open ratio.
    This version is a convenience function and will block; the GUI uses a timer instead.
    """
    if avatar_inst is None:
        raise RuntimeError("Avatar is not available")

    try:
        while True:
            level = get_volume_level()
            if level >= 0.0:
                try:
                    avatar_inst.setMouthOpenRatio(level)
                except Exception:
                    try:
                        avatar_inst.setMouthOpenRatio(float(level))
                    except Exception:
                        pass
            time.sleep(poll_interval)
    except KeyboardInterrupt:
        try:
            if hasattr(avatar_inst, "stop"):
                avatar_inst.stop()
        except Exception:
            pass
        print("Stopped by user.")


class AvatarWindow(QLabel):
    """UI window to display the avatar face."""
    def __init__(self, avatar_inst):
        super().__init__()
        self.avatar = avatar_inst
        self.setWindowTitle("M5Stack Avatar")
        self.resize(320, 240)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Set up the avatar to call our update method on each frame
        self.avatar.frame_callback = self.update_frame
        
        # Timer to update volume level
        self.volume_timer = QTimer()
        self.volume_timer.timeout.connect(self.update_volume)
        self.volume_timer.start(100)  # 100ms interval
        
    def update_frame(self, pil_image: Image.Image):
        """Called by avatar when a new frame is drawn."""
        if pil_image is None:
            return
        
        # Convert PIL Image to QPixmap
        img_array = np.array(pil_image)
        h, w, ch = img_array.shape
        bytes_per_line = ch * w
        
        # Create QImage from numpy array
        q_image = QImage(img_array.data, w, h, bytes_per_line, QImage.Format.Format_RGB888)
        pixmap = QPixmap.fromImage(q_image)
        
        # Update the label
        self.setPixmap(pixmap)
        
    def update_volume(self):
        """Update mouth open ratio based on system volume level."""
        level = get_volume_level()
        if level >= 0.0:
            # Amplify the volume level for better visual effect
            amplified_level = min(1.0, level * 10.0)  # Amplify by 10x
            amplified_level = amplified_level ** 0.5
            self.avatar.setMouthOpenRatio(amplified_level)
    
    def closeEvent(self, event):
        """Clean up when window is closed."""
        self.volume_timer.stop()
        try:
            self.avatar.stop()
        except Exception:
            pass
        event.accept()


def main():
    if Avatar is None:
        print("Avatar implementation not found. Please provide the converted Avatar Python package.")
        sys.exit(1)

    # Initialize audio stream (optional)
    if not init_audio_stream():
        print("Warning: Audio stream initialization failed. Lip sync from mic will not work.")
    
    # Create QApplication
    app = QApplication(sys.argv)
    
    # Create and configure avatar
    avatar_inst = Avatar()
    setup(avatar_inst)
    
    # Create and show window
    window = AvatarWindow(avatar_inst)
    window.show()
    
    try:
        result = app.exec()
    finally:
        # Clean up audio stream
        close_audio_stream()
    
    sys.exit(result)


if __name__ == "__main__":
    main()