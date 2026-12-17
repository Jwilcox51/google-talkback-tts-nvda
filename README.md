# Google TalkBack TTS

Version 0.3.0, by Johnathon Wilcox.

Prototype NVDA add-on inspired by Google TalkBack voices. TalkBack uses
the Android text-to-speech engine chosen on the phone, usually Google
Speech Recognition and Synthesis. Only the TalkBack voice itself will be
included, not reviewers.

## Commands

- **NVDA+Alt+F** — Google TalkBack female voice
- **NVDA+Alt+M** — Google TalkBack male voice (sample pending)
- **NVDA+Alt+G** — TalkBack lesson 4 voice
- **NVDA+Alt+0** — stop

Female sample added from TalkBack video; male pending. This is not a full synthesizer yet.
Goal: NVDA synthesizer driver selectable with Ctrl+Insert+S, each voice
separate, device voice only even if some words are missing.

## Credits

Built with Muse from Meta (Angie), working with Johnathon Wilcox.
GitHub collaboration has been requested; GitHub Copilot had not been used
to build this add-on as of version 0.3.0.

## Python compatibility

Compatible with current Python version used by NVDA 2026 and later: Python 3.13, 64-bit. Pure Python, no native DLLs; compatible with both 64-bit NVDA 2026+ (Python 3.13) and older 32-bit NVDA, subject to API/testing.

