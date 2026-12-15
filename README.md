# API Shield

**A notes-management REST API built with Python, FastAPI, SQLAlchemy, SQLite, and Pydantic.**

API Shield is a cybersecurity-focused project hosted and supervised by SECURENTS ENET'com. It explores secure REST API development, authentication, authorization, input validation, and common API vulnerabilities.

The long-term objective is to let users register, authenticate, and manage their own private notes while preventing unauthorized access to other users' data.

> **Development status:** Phase 1 — API Foundation is implemented. Authentication and authorization are not implemented yet. The current CRUD endpoints are an educational development baseline and are **not production-secure**.

## Project goals

- Build a REST API using FastAPI.
- Store users and notes using SQLite and SQLAlchemy.
- Validate incoming data with Pydantic.
- Add secure password hashing and JWT-based authentication.
- Enforce resource ownership and prevent Broken Object Level Authorization (BOLA).
- Add security controls such as rate limiting and security logging.
- Verify legitimate and unauthorized requests through testing.

## Technology stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | REST API framework |
| Uvicorn | ASGI development server |
| SQLAlchemy | ORM and database interaction |
| SQLite | Relational database |
| Pydantic | Request validation and response serialization |

Automated testing with pytest is planned for a later phase. Phase 1 behavior has so far been checked with local scripts and requests through the interactive API documentation.

## Project structure

```text
API-Shield/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
├── docs/
│   ├── DEVELOPMENT_LOG.md
│   └── PHASE_1.md
├── test_schema.py
├── requirements.txt
├── .gitignore
└── README.md
```

The structure will evolve as authentication, security controls, and automated tests are added.

## Phase 1 — API Foundation

### Implemented

- [x] Initialize the FastAPI application and health-check endpoint.
- [x] Configure SQLite and SQLAlchemy.
- [x] Define the `User` and `Note` database models.
- [x] Enforce SQLite foreign-key checks on database connections.
- [x] Add unique username and email constraints.
- [x] Add a composite uniqueness constraint on note owner and content.
- [x] Define Pydantic request and response schemas.
- [x] Reject unexpected request fields and validate required title/content fields.
- [x] Implement basic create, list, update, and delete note endpoints.
- [x] Manually verify the CRUD flow and selected validation/not-found cases.

See [Phase 1 technical documentation](docs/PHASE_1.md) and the [development log](docs/DEVELOPMENT_LOG.md) for details.

### Current API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check API health |
| POST | `/notes` | Create a note |
| GET | `/notes` | List notes |
| PUT | `/notes/{note_id}` | Update an existing note |
| DELETE | `/notes/{note_id}` | Delete a note |

The interactive OpenAPI documentation is available at `http://127.0.0.1:8000/docs` while the development server is running.

### Known limitations at the end of Phase 1

The current endpoints are intentionally basic and must not be treated as secure multi-user functionality:

- There is no registration, login, password verification, or token authentication.
- Creating a note currently assigns `owner_id=1` in the server code.
- Listing notes currently returns notes belonging to all users.
- Update and delete operations check whether a note exists, but do not check whether the requester owns it.
- The API therefore does not yet prevent BOLA / unauthorized cross-user access.
- The database's foreign-key and uniqueness constraints protect data integrity; they do not provide API authorization.

These limitations are targets for the authentication and security phases.

## Development roadmap

### Phase 1 — API Foundation
- [x] FastAPI application and database foundation
- [x] User and Note models and integrity constraints
- [x] Pydantic schemas and basic note CRUD endpoints
- [x] Manual functional checks

### Phase 2 — Authentication
- [ ] User registration
- [ ] Secure password hashing
- [ ] User login
- [ ] JWT access tokens
- [ ] Protected API endpoints

### Phase 3 — Security Controls
- [ ] Enforce resource ownership
- [ ] Prevent BOLA vulnerabilities
- [ ] Strengthen input validation
- [ ] Implement rate limiting
- [ ] Add security logging
- [ ] Review SQL injection protections

### Phase 4 — Testing and Demonstration
- [ ] Set up automated tests with pytest
- [ ] Test authentication and authorization
- [ ] Test cross-user access restrictions
- [ ] Test invalid and malicious inputs
- [ ] Prepare a final security demonstration

## Running the project

### 1. Clone the repository

```bash
git clone https://github.com/Yasine-Msekni/API-Shield.git
cd API-Shield
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the development server

Run this command from the repository root:

```bash
uvicorn app.main:app --reload
```

### 5. Open the API documentation

Visit:

```text
http://127.0.0.1:8000/docs
```

The SQLite database URL is configured in `app/database.py` as `sqlite:///./api_shield.db`. The database file is local development data and is excluded from Git.

## Security objective: prevent BOLA

A central project objective is ensuring that one user cannot access another user's notes.

For example:

1. User A creates a private note.
2. User B attempts to retrieve or modify that note.
3. The API must reject the unauthorized request.

The authenticated identity must determine resource ownership. The API must never trust a client-supplied owner ID as proof of ownership.

## Disclaimer

API Shield is an educational cybersecurity project developed for learning and demonstration purposes. The current Phase 1 implementation is incomplete from a security perspective and is not intended for production deployment.

---

**Project:** API Shield  
**Repository:** https://github.com/Yasine-Msekni/API-Shield
