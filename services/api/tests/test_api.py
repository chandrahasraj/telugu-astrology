from fastapi.testclient import TestClient

from app.main import app
from app.core.models import BirthResponse


class FakeBirthService:
    def compute(self, payload, request_id: str):
        response = BirthResponse(
            input_normalized={
                "dob": payload.dob,
                "tob_local": payload.tob,
                "place": payload.place,
                "lat": 17.385,
                "lon": 78.4867,
                "tz": "Asia/Kolkata",
                "local_datetime": "1990-01-01T10:30:00+05:30",
                "utc_datetime": "1990-01-01T05:00:00+00:00",
            },
            profile={
                "calculation_method": "DRIK_SWISS_EPHEMERIS",
                "ayanamsa": "LAHIRI",
                "node_type": "MEAN",
                "house_system": "WHOLE_SIGN_FOR_DISPLAY",
            },
            raw={
                "jd_ut": 2447892.9375,
                "sidereal_longitudes_deg": {"sun": 10.0, "moon": 46.0, "rahu": 120.0, "ketu": 300.0},
                "ascendant_deg": 88.0,
            },
            derived={
                "janma_rasi": {"index": 1, "name_en": "Vrishabha", "name_te": "వృషభ"},
                "nakshatra": {"index": 3, "name_en": "Rohini", "name_te": "రోహిణి"},
                "pada": 2,
                "tithi": {"index": 4, "name_en": "Chaturthi", "paksha": "Shukla"},
                "yoga": {"index": 5, "name_en": "Shobhana"},
                "karana": {"index": 7, "name_en": "Vishti"},
                "lagna_rasi": {"index": 2, "name_en": "Mithuna", "name_te": "మిథున"},
            },
            debug={"boundary_margins_deg": {}, "warnings": []},
        )
        return type("Result", (), {"response": response, "request_id": request_id})()


def test_compute_birth():
    app.state.birth_service = FakeBirthService()

    client = TestClient(app)
    response = client.post(
        "/v1/compute/birth",
        json={
            "first_name": "Test",
            "last_name": "User",
            "dob": "1990-01-01",
            "tob": "10:30",
            "place": "Hyderabad",
            "options": {"debug": True},
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["profile"]["ayanamsa"] == "LAHIRI"
    assert "janma_rasi" in body["derived"]
    assert "debug" in body
