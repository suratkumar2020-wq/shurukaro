# ShuruKaro

**Solo builder:** Surat Kumar  
**Sarvam Year-End Hackathon** · Dec 25–30, 2026  
**Track:** Resolution 05 · Stop Procrastinating

When a dozen tasks compete for attention, even picking the first one can feel like work.  
ShuruKaro turns a spoken brain dump in Hinglish or another Indian language into one five-minute action, then checks in with a friendly voice.

## Day 1 · Dec 25

Initialized the repository and added a Sarvam 105B Conversations V2 smoke test.

## Windows PowerShell setup

From the repository root, run these commands. Skip the copy step if you already have a local `.env`.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade -r requirements.txt
Copy-Item .env.example .env
notepad .env
```

Replace the placeholder with your Sarvam API key and save `.env` locally. Keep this file out of Git.
Run the smoke test to print one short Hinglish nudge.

```powershell
python sarvam_ping.py
```

## Planned Sarvam AI stack

- Speech recognition — `saaras:v4`
- Conversation and action planning — `sarvam-105b-conversations` / `sarvam-105b`
- Spoken check-ins — `bulbul:v4-flash`
