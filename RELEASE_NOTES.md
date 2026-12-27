# JAVA1KIND™ Vendor Compliance API — Release Notes

**Copyright © Devin B. Royal. All Rights Reserved.**

## v1.0.0 — Initial Commercial Release (2026-11-25)

### What's included
- Complete FastAPI application with domain-specific business logic
- Multi-tenant authentication (API key, SHA-256 hashing, constant-time comparison)
- Rate limiting (configurable, per-tenant, per-minute)
- SQLite persistence with WAL mode
- Structured audit logging with correlation IDs
- Dockerfile for container deployment
- Dockerfile included (Kubernetes manifests are NOT included)
- 10 functional acceptance tests, all passing

### Qualification
- 10 tests executed: 10 passed, 0 failed
- Authentication enforcement verified
- Tenant isolation verified
- Business invariants verified

### Known limitations
- SQLite is suitable for development and small-scale production. For high-concurrency production use, migrate to PostgreSQL.
- API key authentication only. JWT or OAuth2 would require additional implementation.
- Runs as a single process. For horizontal scaling, add a shared PostgreSQL backend.
