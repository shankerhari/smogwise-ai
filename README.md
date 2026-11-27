# SmogWise AI
Hack2Skill Challenge 6: Urban Air Quality Assistant.

A household clean-air planner with scenario and current modelled US AQI, indoor air guidance, avoided tailpipe CO2 calculations, community scenarios and optional Google Gemini generation.

## Run locally
Python 3.11+ recommended.
```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
## Enable GenAI
Obtain a Gemini API key from https://aistudio.google.com/apikey . Set `GEMINI_API_KEY` as an environment variable or in `.streamlit/secrets.toml` (never commit this file). Optionally set `GEMINI_MODEL` to an available model; default is `gemini-2.5-flash`. Free quota and model availability vary. Without a key the app provides explicitly labelled rule-based plans.
## Deploy
Create a public GitHub repository `smogwise-ai`, upload all project files, then visit https://share.streamlit.io/ and deploy `app.py` from the repository. Set `GEMINI_API_KEY` and optionally `GEMINI_MODEL` in Advanced settings / Secrets. Do not commit secrets.
## Data and limitations
Open-Meteo / CAMS provides modelled outdoor air quality, not station observations. US AQI, not CPCB AQI. Demo values are simulated. Community totals are scenarios, not measured participation. Factors for tailpipe CO2 are illustrative; no AQI or clinical benefit is quantified. AI output is educational, not medical advice; prompt guardrails are not a guarantee. No persistent accounts or database. Selected household context is sent to Google only when AI is requested. Public deployment may consume the owner's API quota; add authentication/rate limits for production.
## References
- https://open-meteo.com/en/docs/air-quality-api
- https://www.airnow.gov/aqi/aqi-basics/
- https://www.epa.gov/indoor-air-quality-iaq
- https://www.who.int/health-topics/air-pollution
