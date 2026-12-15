# API & Error Contract

FastAPI auto-generates endpoint schemas at `/docs`. This document defines cross-cutting conventions that apply to all routes.

## 1. Versioning & Base Path
* All endpoints are prefixed with `/api/v1`.
* Breaking changes require a new version prefix (`/api/v2`).

## 2. Authentication
* Protected routes require `Authorization: Bearer <access_token>`.
* Unauthenticated requests return `401 Unauthorized`.
* Authenticated requests targeting another user's resources return `403 Forbidden` (or `404 Not Found` to avoid leaking resource existence).

## 3. Standard Error Envelope
All non-2xx responses follow a consistent JSON structure:

```json
{
  "error": {
    "code": "404",
    "message": "User does not exist"
  }
}