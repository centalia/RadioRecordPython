import shutil
import subprocess

def is_mpv_installed():
    return shutil.which("mpv") is not None

class Player():
    def __init__(self):
        self.process = None

    def play(self, url):
        if not is_mpv_installed():
            raise FileNotFoundError("mpv is not installed")
        self.stop()
        self.process = subprocess.Popen(
            ["mpv", "--no-video", "--no-terminal", url],
        )

    def stop(self):
        if self.process is not None:
            self.process.terminate()
            self.process.wait()
            self.process = None

