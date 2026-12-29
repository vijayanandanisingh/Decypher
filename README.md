# DOOMSDAY: DECypher

An AI-Assisted Cyber Deception and Threat Intelligence Platform.

## Project Overview

DECypher uses simulated digital decoys to detect and monitor suspicious interactions.

## Team Project

Cybersecurity Hackathon – Project Doomsday

## AI Incident Analysis

DECypher includes an AI-powered incident analysis module using Google's Gemini API.

### Features

- Generates a summary of detected incidents.
- Identifies possible suspicious activity based on supplied evidence.
- Explains risk scores and severity levels according to DECYPHER detection rules.
- Suggests defensive actions within the simulated environment.
- Describes limitations of the available incident data.
- Validates incident inputs and AI-generated responses.

### AI Module

The AI analyzer is located in `ai/analyzer.py`.

Main function:

`analyze_incident(incident_data: dict) -> dict`

It accepts incident and alert information and returns a structured analysis containing:

- `summary`
- `likely_activity`
- `risk_interpretation`
- `recommended_actions`
- `limitations`

### Setup

1. Install the Gemini SDK:

   `pip install google-genai`

2. Configure your Gemini API key as the `GEMINI_API_KEY` environment variable.

3. Optionally configure `GEMINI_MODEL` to select a model. The default is `gemini-3.5-flash-lite`.

**Security:** Never commit API keys or `.env` files to the repository.

### Testing

Install pytest:

`pip install pytest`

Run the AI analyzer tests:

`python -m pytest tests/test_analyzer.py -v`

The test suite covers:
- Incident input validation.
- AI response validation.
- Successful mocked Gemini analysis.
- Invalid JSON response handling.

### Limitations

- Analysis is based only on the incident and alert data supplied to the AI module.
- AI-generated conclusions are advisory and should not be treated as confirmed findings.
- AI analysis does not replace the rule-based detection system.
- Backend integration is handled separately.
