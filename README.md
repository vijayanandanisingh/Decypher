# DOOMSDAY: DECypher

An AI-Assisted Cyber Deception and Threat Intelligence Platform.

## Project Overview

DECypher uses simulated digital decoys to detect and monitor suspicious interactions. It combines rule-based detection, backend event storage, and AI-assisted incident analysis.

## AI Incident Analysis

DECypher uses Google's Gemini API to analyze detected incidents.

### Features

- Summarizes detected incidents.
- Identifies possible suspicious activity from supplied evidence.
- Interprets risk scores and severity levels.
- Suggests defensive actions within the simulated environment.
- Explains limitations of the available incident data.
- Validates incident inputs and AI-generated responses.

### AI Module

The AI analyzer is located in `ai/analyzer.py`.

Main function:

`analyze_incident(incident_data: dict) -> dict`

It returns:

- `summary`
- `likely_activity`
- `risk_interpretation`
- `recommended_actions`
- `limitations`

## Setup

1. Install the project dependencies:

   `pip install -r backend/requirements.txt`

2. Configure `GEMINI_API_KEY` as an environment variable before starting the backend.

3. Optionally configure `GEMINI_MODEL` to select a Gemini model. The default is `gemini-3.5-flash-lite`.

4. Start the backend from the project root:

   `python -m uvicorn main:app --app-dir backend --reload`

**Security:** Never commit API keys or `.env` files to the repository.

## Testing

Run the complete test suite:

`python -m pytest -v`

The tests cover detection rules, incident input validation, AI response validation, and mocked Gemini analysis.

## Limitations

- Analysis is based only on the incident and alert data supplied to the AI module.
- AI-generated conclusions are advisory and are not confirmed findings.
- AI analysis does not replace the rule-based detection system.
- If AI analysis fails, the backend can retain the incident without an AI analysis result.
