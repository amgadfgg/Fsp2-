FSP Hannover Free AI
1. Create a Groq API key at https://console.groq.com/keys (free quotas subject to provider limits).
2. Install Python 3. Open terminal in this folder.
Windows PowerShell: $env:GROQ_API_KEY='YOUR_KEY'
macOS/Linux: export GROQ_API_KEY='YOUR_KEY'
3. Run python server.py (or python3 server.py).
4. Open http://localhost:8000 in Chrome. Open the AI simulation, select role and personality, start a case. Press microphone once to record and again to stop.
The key stays on the server. Audio and fictional case dialogue are sent to Groq. Do not use real patient data. Browser TTS remains device-dependent. Local server is not a public deployment. Existing HTML CDN dependencies remain.
