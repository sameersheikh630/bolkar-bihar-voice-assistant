# BolKar — Bihar Government Services Voice Assistant

A small voice-first prototype for helping citizens understand Bihar RTPS certificate services. Built with Flask and browser-native Web Speech APIs. No paid API key or secret is required.

## Core demo flow
1. Open the app in Chrome or Edge.
2. Select Hindi or English (India).
3. Press the microphone and say: **“मुझे income certificate बनवाना है”**.
4. Review/correct the recognized transcript and press **पूछें**.
5. BolKar speaks a simple explanation, displays a preparation checklist, and links to Bihar's official ServicePlus portal.

## Run locally (Windows 11)
Install Docker Desktop, open PowerShell in this folder, then run:

```powershell
docker compose up --build
```

Open http://localhost:5000

Without Docker:

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
py app.py
```

Then open http://localhost:5000.

## Voice and browser requirements
- Use a current Chrome or Edge browser.
- Allow microphone permission.
- Browser speech recognition may require an internet connection and browser/vendor speech services.
- If speech recognition is unavailable, use the text box. The spoken response uses browser text-to-speech where supported.
- Hindi and English (India) recognition are selectable. Mixed Hindi-English speech is demonstrated using Hindi recognition; accuracy varies by device, accent, microphone and background noise. Bhojpuri-specific recognition is not claimed in this prototype.
- Noise recovery: speak near the microphone, reduce background noise, review the transcript, and retry or type if recognition fails.

## Scope and safety
This is a prototype guidance assistant, not a government service and not an application-submission agent. It does not collect identity documents, Aadhaar numbers, OTPs, passwords or application credentials. It does not submit forms or make eligibility decisions. Document examples are indicative only; exact requirements, fees, eligibility and current rules must be checked on the official portal.

Official source used for Bihar certificate service routing:
https://serviceonline.bihar.gov.in/

## API
- `GET /` — web app
- `POST /api/ask` — accepts JSON `{ "message": "...", "language": "hi-IN" }`
- `GET /health` — health check

## YouTube demo outline (2–3 minutes)
1. Introduce BolKar and the problem (15 sec).
2. Show the language selector and microphone permission (15 sec).
3. Say “मुझे income certificate बनवाना है” (20 sec).
4. Show the transcript, submit, and play the spoken response (30 sec).
5. Show the checklist and official portal link (25 sec).
6. Demonstrate an unclear/noisy input recovery or type fallback (20 sec).
7. Explain limitations and next steps (20 sec).

## Suggested GitHub repository
`bolkar-bihar-voice-assistant`

## License
MIT
