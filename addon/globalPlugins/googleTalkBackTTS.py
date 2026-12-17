import os
import ctypes
import ui
from scriptHandler import script
import globalPluginHandler

ADDON_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOICES = {
    "female": ("Google TalkBack female voice", os.path.join(ADDON_DIR, "samples", "female.mp3")),
    "male": ("Google TalkBack male voice", os.path.join(ADDON_DIR, "samples", "male.mp3")),
    "lesson4": ("Google TalkBack lesson 4 voice", os.path.join(ADDON_DIR, "samples", "lesson4.mp3")),
}
_alias = "googleTalkBackTTS"

def _play(key):
    name, path = VOICES[key]
    if not os.path.isfile(path):
        ui.message(f"{name} sample not included yet. Send a TalkBack video.")
        return
    winmm = ctypes.windll.winmm
    winmm.mciSendStringW(f'close {_alias}', None, 0, None)
    winmm.mciSendStringW(f'open "{path}" type mpegvideo alias {_alias}', None, 0, None)
    winmm.mciSendStringW(f'play {_alias}', None, 0, None)
    ui.message(f"Playing {name}")

class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    @script(description="Play Google TalkBack female voice sample", gesture="kb:NVDA+alt+f")
    def script_female(self, gesture):
        _play("female")

    @script(description="Play Google TalkBack male voice sample", gesture="kb:NVDA+alt+m")
    def script_male(self, gesture):
        _play("male")

    @script(description="Play Google TalkBack lesson 4 sample", gesture="kb:NVDA+alt+g")
    def script_lesson4(self, gesture):
        _play("lesson4")

    @script(description="Stop sample", gesture="kb:NVDA+alt+0")
    def script_stop(self, gesture):
        ctypes.windll.winmm.mciSendStringW(f'close {_alias}', None, 0, None)
        ui.message("Stopped")
