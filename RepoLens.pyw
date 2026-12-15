"""Windows launcher: start or reuse the local server and open the browser."""
import ctypes
import sys

sys.dont_write_bytecode = True
from serve import run

try:
    run(open_browser=True)
except (OSError, ValueError, RuntimeError) as error:
    ctypes.windll.user32.MessageBoxW(None, str(error), 'RepoLens', 0x10)
