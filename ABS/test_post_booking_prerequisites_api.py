import requests
import pytest
import json

# === Base API URL ===
BASE_URL = "https://input-backend.api.dehat.co/booking-prerequisites/v1"

# === Query Parameters ===
PARAMS = {
    "app_code": "dehaat_business",
    "lang": "en"
}

# === Headers from latest cURL ===
HEADERS = {
    "api-request-trace-id": "b913814f-0ce8-4811-bcea-cbc6ac11bc18",
    "X-Request-ID": "b913814f-0ce8-4811-bcea-cbc6ac11bc18",
    "X-APP-VERSION": "1007",
    "deviceId": "60731423d5685a51",
    "googleAdId": "998e1c3c-cfcc-4f37-8ace-2db98f43e7fb",
    "Content-Type": "application/json",
    "Authorization": "Bearer eyJhbGciOiJSUzI1NiIsInR5cCIgOiAiSldUIiwia2lkIiA6ICJWcnkxU3R2ZXFUMWswUGZpUWNhN0RLcWpKWjZEZ0NwWTAwanZIUHpwbk5ZIn0.eyJleHAiOjE3NjU5NTY1ODIsImlhdCI6MTc2NTc4Mzc4MiwiYXV0aF90aW1lIjoxNzY1NDMzMzI4LCJqdGkiOiIwYzU1YzAwOS0xMzM5LTRjMjgtOGFiOS01YTQ5MGVlN2ExNWEiLCJpc3MiOiJodHRwczovL29pZGMuZGVoYXQuY28vYXV0aC9yZWFsbXMvZGVoYWF0IiwiYXVkIjpbImNvcmUtYXBpIiwia2hldGkiLCJvZG9vIiwiaW5wdXQtYmFja2VuZC1kamFuZ28tYWRtaW4iLCJpZGVudGl0eS1tYXN0ZXIiLCJhY2NvdW50Il0sInN1YiI6ImFlZDQ0YTY2LTI5YzEtNDc5Ny04MmRmLTcyZmFmMjlmOWY2OCIsInR5cCI6IkJlYXJlciIsImF6cCI6ImJ1c2luZXNzYXBwIiwibm9uY2UiOiJ3aFRlRDNlVzhQREFHeGJWNi1FQ3hnIiwic2Vzc2lvbl9zdGF0ZSI6ImU3YzU1YmExLTZmZjQtNDlhNi1iMjgzLWZkMzgzYTM5ZTQyNSIsImFsbG93ZWQtb3JpZ2lucyI6WyIqIl0sInJlYWxtX2FjY2VzcyI6eyJyb2xlcyI6WyJvZmZsaW5lX2FjY2VzcyIsInVtYV9hdXRob3JpemF0aW9uIiwiZGVmYXVsdC1yb2xlcy1kZWhhYXQiXX0sInJlc291cmNlX2FjY2VzcyI6eyJhY2NvdW50Ijp7InJvbGVzIjpbIm1hbmFnZS1hY2NvdW50IiwibWFuYWdlLWFjY291bnQtbGlua3MiLCJ2aWV3LXByb2ZpbGUiXX19LCJzY29wZSI6Im9wZW5pZCBvZmZsaW5lX2FjY2VzcyBtb2JpbGUgaWRlbnRpdHktbWFzdGVyLWF1ZGllbmNlIHByb2ZpbGUgZW1haWwgaW5wdXQtYmFja2VuZC1hdWRpZW5jZSBjc2MiLCJzaWQiOiJlN2M1NWJhMS02ZmY0LTQ5YTYtYjI4My1mZDM4M2EzOWU0MjUiLCJlbWFpbF92ZXJpZmllZCI6ZmFsc2UsIm5hbWUiOiJBc2hvayBLdW1hciBNYW5kYWwiLCJwcmVmZXJyZWRfdXNlcm5hbWUiOiJmNmEzY2Q4NS0yYjBmLTQxNWUtYTgwOC1mZWVmMjNkYTNlNDUiLCJnaXZlbl9uYW1lIjoiQXNob2sgS3VtYXIiLCJtb2JpbGVfbnVtYmVyIjoiNzc4Mjk0ODgzMCIsImZhbWlseV9uYW1lIjoiTWFuZGFsIiwiZW1haWwiOiJuYW5kdGVtcEBhZ3Jldm9sdXRpb24uaW4ifQ.HD3V0_vxMaKX7qsZ7KkRlZmIQ62YJv39gjQPDfY1VKmj3CctiH8hybdaPUomAKaslc9oxVKykBvXrUCpECal6a5b6VEy5h3h--x91VrC5w-xkag3S8g_QHPGveS0CR7bSKHEtf7BW60mw1JbGB87g2axeEuLvQ6XNzZ-f5JVoZR9FsHPGCmKP11H4lxN6CFjtKXRTJ2JKWVmyKPEZpt2o7bmlBywz73Tc4roAIy9tk8c_5ILC9-HEamckH4ZwBwXmZzACO96Krssa1XIqzLD1VEFM88iPm4F4h3TpT9O9hfJix2dfTXMVswyJpQBeP8Uak-e8560BNeOaJ63LVA4uQ"
}

# === Updated Payload ===
PAYLOAD = {
    "products": [{"product_template_id": "2817", "weight": "15"}],
    "scheme_id": "12773"
}


@pytest.mark.api
def test_post_booking_prerequisites():
    """Test latest POST /booking-prerequisites/v1 API"""

    response = requests.post(BASE_URL, headers=HEADERS, params=PARAMS, json=PAYLOAD, timeout=20)

    # --- STATUS CODE CHECK ---
    assert response.status_code == 200, f"Expected 200 OK, got {response.status_code}"

    json_data = response.json()
    print("Response JSON:", json.dumps(json_data, indent=2))

    # --- BASIC STRUCTURE CHECK ---
    assert "data" in json_data, "Missing 'data' key"
    data = json_data["data"]

    # --- EXPECTED KEYS ---
    expected_keys = ["amount", "slab_id", "prev_booking_amount"]
    missing = [k for k in expected_keys if k not in data]
    assert not missing, f"Missing fields in response: {missing}"

    # --- VALUE VALIDATIONS ---
    assert float(data["amount"]) >= 0, "Amount should be >= 0"
    assert isinstance(data["slab_id"], int), "slab_id should be integer"
    assert str(data["prev_booking_amount"]).isdigit(), "prev_booking_amount should be numeric string"

    print(f"✅ PASSED | slab_id={data['slab_id']}, amount={data['amount']}, previous={data['prev_booking_amount']}")