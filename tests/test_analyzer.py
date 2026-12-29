
import json
import pytest
import ai.analyzer as analyzer
from ai.analyzer import validate_input, validate_response


def create_incident_data(reasons, risk_score, severity):
    return {
        "incident": {
            "incident_id": 1,
            "title": "Repeated access to decoy assets",
            "description": "Suspicious interactions detected.",
            "severity": severity,
            "status": "open",
            "timestamp": "2026-12-29T10:00:00"
        },
        "alert": {
            "id": 1,
            "alert_id": "test001",
            "risk_score": risk_score,
            "severity": severity,
            "reasons": reasons
        }
    }


def test_repeated_interactions():
    data = create_incident_data(
        ["Repeated interactions with the same decoy"],
        30,
        "Medium"
    )
    validate_input(data)


def test_multiple_decoys():
    data = create_incident_data(
        ["Multiple different decoys accessed"],
        20,
        "Low"
    )
    validate_input(data)


def test_rapid_activity():
    data = create_incident_data(
        ["Rapid interactions detected"],
        30,
        "Medium"
    )
    validate_input(data)


def test_all_conditions():
    data = create_incident_data(
        [
            "Repeated interactions with the same decoy",
            "Multiple different decoys accessed",
            "Rapid interactions detected"
        ],
        80,
        "Critical"
    )
    validate_input(data)


def test_missing_incident_data():
    with pytest.raises(ValueError):
        validate_input({})


def test_invalid_reasons():
    data = create_incident_data("invalid", 30, "Medium")

    with pytest.raises(ValueError):
        validate_input(data)

def test_valid_ai_response():
    response = {
        "summary": "Suspicious activity detected.",
        "likely_activity": "Possible reconnaissance.",
        "risk_interpretation": "Critical risk based on detection rules.",
        "recommended_actions": ["Review simulated decoy interactions."],
        "limitations": "Analysis uses only supplied data."
    }

    result = validate_response(response)
    assert result == response


def test_incomplete_ai_response():
    response = {
        "summary": "Suspicious activity detected."
    }

    with pytest.raises(ValueError):
        validate_response(response)

def test_analyze_incident_success(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")

    expected_response = {
        "summary": "Suspicious activity detected.",
        "likely_activity": "Possible reconnaissance.",
        "risk_interpretation": "Critical risk.",
        "recommended_actions": ["Review simulated interactions."],
        "limitations": "Based on supplied data only."
    }

    class FakeModels:
        def generate_content(self, **kwargs):
            class Response:
                text = json.dumps(expected_response)

            return Response()

    class FakeClient:
        def __init__(self, api_key):
            self.models = FakeModels()

    monkeypatch.setattr(analyzer.genai, "Client", FakeClient)

    data = create_incident_data(
        ["Repeated interactions with the same decoy"],
        30,
        "Medium"
    )

    result = analyzer.analyze_incident(data)

    assert result == expected_response


def test_analyze_incident_invalid_json(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")

    class FakeModels:
        def generate_content(self, **kwargs):
            class Response:
                text = "Invalid JSON"

            return Response()

    class FakeClient:
        def __init__(self, api_key):
            self.models = FakeModels()

    monkeypatch.setattr(analyzer.genai, "Client", FakeClient)

    data = create_incident_data([], 0, "Low")

    with pytest.raises(RuntimeError):
        analyzer.analyze_incident(data)