import requests
import pytest
import json

# === Base URL (NEW SCHEME 12773) ===
BASE_URL = "https://input-backend.api.dehat.co/schemes/12773/v2"

# === Query Params ===
PARAMS = {
    "type": "ABS",
    "app_code": "dehaat_business",
    "lang": "en"
}

# === Headers (UPDATED with your fresh token + trace IDs) ===
HEADERS = {
    "api-request-trace-id": "e04df9dd-97ab-4d9a-b658-cfc7124ac0f6",
    "X-Request-ID": "e04df9dd-97ab-4d9a-b658-cfc7124ac0f6",
    "X-APP-VERSION": "1007",
    "deviceId": "60731423d5685a51",
    "googleAdId": "998e1c3c-cfcc-4f37-8ace-2db98f43e7fb",
    "Content-Type": "application/json",

    # === Your fresh token goes here ===
    "Authorization": "Bearer eyJhbGciOiJSUzI1NiIsInR5cCIgOiAiSldUIiwia2lkIiA6ICJWcnkxU3R2ZXFUMWswUGZpUWNhN0RLcWpKWjZEZ0NwWTAwanZIUHpwbk5ZIn0.eyJleHAiOjE3NjU5NTY1NjQsImlhdCI6MTc2NTc4Mzc2NCwiYXV0aF90aW1lIjoxNzY1NDMzMzI4LCJqdGkiOiJmNzIyZDk2NS04NDg1LTRkZDctOTI2MC0yN2FiMDhiZjljNzciLCJpc3MiOiJodHRwczovL29pZGMuZGVoYXQuY28vYXV0aC9yZWFsbXMvZGVoYWF0IiwiYXVkIjpbImNvcmUtYXBpIiwia2hldGkiLCJvZG9vIiwiaW5wdXQtYmFja2VuZC1kamFuZ28tYWRtaW4iLCJpZGVudGl0eS1tYXN0ZXIiLCJhY2NvdW50Il0sInN1YiI6ImFlZDQ0YTY2LTI5YzEtNDc5Ny04MmRmLTcyZmFmMjlmOWY2OCIsInR5cCI6IkJlYXJlciIsImF6cCI6ImJ1c2luZXNzYXBwIiwibm9uY2UiOiJ3aFRlRDNlVzhQREFHeGJWNi1FQ3hnIiwic2Vzc2lvbl9zdGF0ZSI6ImU3YzU1YmExLTZmZjQtNDlhNi1iMjgzLWZkMzgzYTM5ZTQyNSIsImFsbG93ZWQtb3JpZ2lucyI6WyIqIl0sInJlYWxtX2FjY2VzcyI6eyJyb2xlcyI6WyJvZmZsaW5lX2FjY2VzcyIsInVtYV9hdXRob3JpemF0aW9uIiwiZGVmYXVsdC1yb2xlcy1kZWhhYXQiXX0sInJlc291cmNlX2FjY2VzcyI6eyJhY2NvdW50Ijp7InJvbGVzIjpbIm1hbmFnZS1hY2NvdW50IiwibWFuYWdlLWFjY291bnQtbGlua3MiLCJ2aWV3LXByb2ZpbGUiXX19LCJzY29wZSI6Im9wZW5pZCBvZmZsaW5lX2FjY2VzcyBtb2JpbGUgaWRlbnRpdHktbWFzdGVyLWF1ZGllbmNlIHByb2ZpbGUgZW1haWwgaW5wdXQtYmFja2VuZC1hdWRpZW5jZSBjc2MiLCJzaWQiOiJlN2M1NWJhMS02ZmY0LTQ5YTYtYjI4My1mZDM4M2EzOWU0MjUiLCJlbWFpbF92ZXJpZmllZCI6ZmFsc2UsIm5hbWUiOiJBc2hvayBLdW1hciBNYW5kYWwiLCJwcmVmZXJyZWRfdXNlcm5hbWUiOiJmNmEzY2Q4NS0yYjBmLTQxNWUtYTgwOC1mZWVmMjNkYTNlNDUiLCJnaXZlbl9uYW1lIjoiQXNob2sgS3VtYXIiLCJtb2JpbGVfbnVtYmVyIjoiNzc4Mjk0ODgzMCIsImZhbWlseV9uYW1lIjoiTWFuZGFsIiwiZW1haWwiOiJuYW5kdGVtcEBhZ3Jldm9sdXRpb24uaW4ifQ.ErNA57jMWTV_DunFVFPuQggE7SSzYj2iYYvzVVcBXNrU2vqL68Q5OiOOkECAPYZfLYtX5HlsrtkrzwLT4SQ5agW1uL6Z47ix2wKpN6GBKU40pxaG7xbgkMbnorUmQTQGAu-8iC2LRdksh3GL2CYzvpX1W_OTmUynkQW6hCHApEUyPc9z7dJnZpNAJuz2mPmvXUHwQtMyZ7Oi8wpCGPQM32oNrfQBJOp-LtxKz6_FJBpDUhXf--sfcKw67JDlr72O38StS71JUU1U5FkdUcTaHUxaRBNm9b5PjFsGpoZOJNHiY63DOaEaodjkOffGlBptEwLK3eauM6UIAQ5w7Ra-yw"
}


@pytest.mark.api
def test_get_scheme_12773_details():
    """Automated Test for GET /schemes/12773/v2"""

    try:
        print("\n🚀 Hitting Scheme API for ID = 12773")

        response = requests.get(BASE_URL, headers=HEADERS, params=PARAMS, timeout=12)
        print(f"HTTP Status: {response.status_code}")

        # === Token or permission issue ===
        if response.status_code in [401, 403]:
            pytest.fail(f"❌ Unauthorized / Forbidden → Status {response.status_code}. Token expired or access denied.")

        # Must be 200 for success
        assert response.status_code == 200, f"Expected 200 OK, got {response.status_code}"

        json_data = response.json()
        print(json.dumps(json_data, indent=2))

        assert "data" in json_data, "❌ 'data' key missing in response"

        data = json_data["data"]

        # Validate required keys
        required = ["id", "name", "description", "status", "products", "slabs"]

        for key in required:
            assert key in data, f"❌ Missing key: {key}"

        # Check scheme ID
        assert data["id"] == "12773", f"Expected scheme id 12773, got {data['id']}"

        # Check product list present
        assert isinstance(data["products"], list) and len(data["products"]) > 0, "❌ No products returned"

        # Slabs list
        assert isinstance(data["slabs"], list), "❌ Slabs should be a list"

        print(f"✅ Scheme '{data['name']}' details retrieved successfully.")

    except Exception as e:
        pytest.fail(f"⚠️ Unexpected Error: {e}")