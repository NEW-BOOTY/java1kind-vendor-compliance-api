# Vendor Compliance API

Created by Devin B. Royal

Copyright © 2026 Devin B. Royal. All Rights Reserved.

## Proprietary source snapshot

This repository contains proprietary JAVA1KIND™ source code created by Devin B. Royal. Publication of this source does not grant a licence to use, copy, modify, distribute, or create derivative works, except where a separate licence file in this repository expressly grants those rights.

Repository visibility at publication: **public**.

### Included source components

- `.` — source component `java1kind-commercial-release-20261126/fixed/JAVA1KIND-COMMERCIAL-RELEASE/PRODUCT_PACKAGES/vendor_compliance` (17 files)

Runtime state, credentials, private keys, environment files, dependency directories, databases, logs, backups, and generated build caches were excluded from this snapshot.

---

## Project README

# JAVA1KIND™ Vendor Compliance API

**Copyright © Devin B. Royal. All Rights Reserved.**
**Version:** 1.0.0
**Category:** Compliance & Risk
**Tests:** 10 passing, 0 failing

---

## What This Does

Track vendor compliance documents, detect expirations, compute compliance scores, and generate audit reports.

This is a production-grade FastAPI application with:
- Multi-tenant authentication (API key with SHA-256 hashing)
- Per-tenant rate limiting
- SQLite persistence with WAL mode and foreign key enforcement
- Structured JSON audit logging with request correlation IDs
- Domain-specific business logic and state machine enforcement
- Tenant isolation — tenants cannot access each other's data
- OpenAPI documentation at `/docs`

---

## Quick Start

```bash
# 1. Install dependencies (Python 3.10+ required)
cd src
pip install -r requirements.txt

# 2. Configure
cp ../.env.example .env
# Edit .env — set API_KEY to a strong random value

# 3. Run
API_KEY=your-key uvicorn app.main:app --host 0.0.0.0 --port 8000

# 4. Test
curl -H "X-API-Key: your-key" http://localhost:8000/health
```

## Docker

```bash
cd src
docker build -t java1kind-vendor_compliance .
docker run -e API_KEY=your-key -p 8000:8000 java1kind-vendor_compliance
```

## Deployment Note

A Dockerfile is included in `src/` for container deployment. Kubernetes manifests are NOT included in this package.

---

## Authentication

All endpoints (except `/health` and `/compliance`) require:
```
X-API-Key: your-api-key
X-Tenant-ID: your-tenant-id
```

Generate a secure key:
```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

---

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | /health | Liveness probe |
| GET | /compliance | Domain metadata and audit info |
| POST/GET | /api/v1/vendor-compliance/... | Domain operations (see /docs) |

---

## Running Tests

From the extracted package root — no PYTHONPATH setup is needed; the test file locates the shipped `src/` directory itself:

```bash
pip install -r src/requirements.txt
python -m pytest tests/test_vendor_compliance.py -v
```

---

## Pricing

| License | Price | Use |
|---------|-------|-----|
| Developer | $147 | Development and evaluation |
| Commercial | $497 | Production application integration |
| Enterprise | $1497 | Expanded enterprise deployment |

---

## Support

For licensing inquiries: Devin B. Royal — JAVA1KIND™

---

*Copyright © Devin B. Royal. All Rights Reserved.*
*JAVA1KIND™ is a trademark of Devin B. Royal.*

---

Created by Devin B. Royal

Copyright © 2026 Devin B. Royal. All Rights Reserved.
