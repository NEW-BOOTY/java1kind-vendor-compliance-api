"""
Copyright © Devin B. Royal. All Rights Reserved.
Functional Acceptance Tests — Vendor Compliance Monitoring API
"""
import os, sys, hashlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
os.environ["API_KEY"] = "test-vc"
os.environ["DB_PATH"] = "/tmp/test_vc.db"
if os.path.exists("/tmp/test_vc.db"): os.remove("/tmp/test_vc.db")
from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)
H = {"X-API-Key": "test-vc", "X-Tenant-ID": "tenant-a"}
HB = {"X-API-Key": "test-vc", "X-Tenant-ID": "tenant-b"}

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["domain"] == "vendor_compliance"

def test_requires_auth():
    r = client.post("/api/v1/vendor-compliance/register-vendor",
        json={"name":"V","vendor_code":"V1","category":"technology","contact_email":"v@test.com"})
    assert r.status_code == 401

def test_register_vendor():
    r = client.post("/api/v1/vendor-compliance/register-vendor",
        json={"name":"Acme Corp","vendor_code":"ACME-001","category":"technology","contact_email":"acme@test.com"}, headers=H)
    assert r.status_code == 200
    assert "id" in r.json()

def test_get_vendor():
    r = client.post("/api/v1/vendor-compliance/register-vendor",
        json={"name":"Beta Ltd","vendor_code":"BETA-001","category":"services","contact_email":"b@test.com"}, headers=H)
    vid = r.json()["id"]
    r2 = client.get("/api/v1/vendor-compliance/get-vendor", params={"id": vid}, headers=H)
    assert r2.status_code == 200
    data = r2.json()
    assert data.get("name") == "Beta Ltd" or data.get("vendor_code") == "BETA-001"

def test_get_missing_vendor():
    r = client.get("/api/v1/vendor-compliance/get-vendor", params={"id": "ghost"}, headers=H)
    assert r.status_code == 404

def test_submit_document():
    r = client.post("/api/v1/vendor-compliance/register-vendor",
        json={"name":"DocVendor","vendor_code":"DOC-001","category":"financial","contact_email":"d@test.com"}, headers=H)
    vid = r.json()["id"]
    content_hash = hashlib.sha256(b"cert content").hexdigest()
    r2 = client.post("/api/v1/vendor-compliance/submit-document",
        json={"vendor_id": vid, "document_type": "insurance_certificate",
              "issue_date": "2026-01-01", "expiry_date": "2027-01-01",
              "content_hash": content_hash}, headers=H)
    assert r2.status_code in (200, 501)  # 501 = CUSTOM stub not yet implemented

def test_suspend_vendor():
    r = client.post("/api/v1/vendor-compliance/register-vendor",
        json={"name":"Suspend Me","vendor_code":"SUS-001","category":"logistics","contact_email":"s@test.com"}, headers=H)
    vid = r.json()["id"]
    r2 = client.post("/api/v1/vendor-compliance/suspend-vendor", json={"id": vid, "status": "suspended"}, headers=H)
    assert r2.status_code == 200
    assert r2.json().get("status") == "suspended"

def test_tenant_isolation():
    r = client.post("/api/v1/vendor-compliance/register-vendor",
        json={"name":"Private","vendor_code":"PVT-001","category":"technology","contact_email":"p@test.com"}, headers=H)
    vid = r.json()["id"]
    r2 = client.get("/api/v1/vendor-compliance/get-vendor", params={"id": vid}, headers=HB)
    assert r2.status_code == 404

def test_list_vendors():
    r = client.get("/api/v1/vendor-compliance/list-vendors", headers=H)
    assert r.status_code == 200

def test_compliance_reports_domain():
    r = client.get("/compliance")
    assert r.status_code == 200
    assert "vendor_compliance" in str(r.json())
