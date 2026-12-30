
import os
import json
from google import genai
from .prompts import INCIDENT_ANALYSIS_PROMPT


def validate_input(data):
    if not isinstance(data, dict):
        raise ValueError("Input must be a dictionary.")

    if not isinstance(data.get("incident"), dict):
        raise ValueError("Incident details are missing.")

    if not isinstance(data.get("alert"), dict):
        raise ValueError("Alert details are missing.")

    incident_fields = [
        "incident_id", "title", "description",
        "severity", "status", "timestamp"
    ]

    alert_fields = [
        "id", "alert_id", "risk_score",
        "severity", "reasons"
    ]

    for field in incident_fields:
        if field not in data["incident"]:
            raise ValueError(f"Missing incident field: {field}")

    for field in alert_fields:
        if field not in data["alert"]:
            raise ValueError(f"Missing alert field: {field}")

    if not isinstance(data["alert"]["reasons"], list):
        raise ValueError("Alert reasons must be a list.")


def validate_response(result):
    required_fields = [
        "summary",
        "likely_activity",
        "risk_interpretation",
        "recommended_actions",
        "limitations"
    ]

    if not isinstance(result, dict):
        raise ValueError("AI response must be a JSON object.")

    for field in required_fields:
        if field not in result:
            raise ValueError(f"Missing AI response field: {field}")

    for field in required_fields:
        if field == "recommended_actions":
            if not isinstance(result[field], list):
                raise ValueError("Recommended actions must be a list.")

            if not all(isinstance(item, str) for item in result[field]):
                raise ValueError("Actions must contain text only.")
        elif not isinstance(result[field], str):
            raise ValueError(f"{field} must contain text.")

    return result


def analyze_incident(incident_data: dict) -> dict:
    validate_input(incident_data)

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not configured.")

    model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

    client = genai.Client(api_key=api_key)

    prompt = (
        INCIDENT_ANALYSIS_PROMPT
        + "\n\nIncident data:\n"
        + json.dumps(incident_data, ensure_ascii=False)
    )

    try:
        response = client.models.generate_content(
            model=model,
            contents=prompt,
            config={
                "response_mime_type": "application/json"
            }
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        result = json.loads(response.text)

        return validate_response(result)

    except Exception as error:
        raise RuntimeError("Incident analysis failed.") from error
