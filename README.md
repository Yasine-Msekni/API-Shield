# API Shield

**A secure notes-management REST API built with Python and FastAPI.**

API Shield is a cybersecurity-focused project Hosted and Supervised by SECURENTS ENET'com designed to explore secure API development, authentication, authorization, input validation, and common API vulnerabilities.

The project aims to build a REST API where users can register, authenticate, and manage their own private notes while preventing unauthorized access to other users' data.

## Project Goals

- Build a REST API using FastAPI.
- Store users and notes using SQLite and SQLAlchemy.
- Implement secure password hashing and JWT-based authentication.
- Enforce resource ownership and prevent Broken Object Level Authorization (BOLA).
- Validate incoming data and handle errors safely.
- Implement security controls such as rate limiting and security logging.
- Test both legitimate and unauthorized API requests.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | REST API framework |
| SQLAlchemy | Database ORM |
| SQLite | Database |
| Pydantic | Data validation and serialization |
| Pytest | Automated testing |

## Project Structure

```text
API-Shield/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
├── requirements.txt
├── .gitignore
└── README.md
```

*The structure will evolve as the project develops.*

## Development Roadmap

### Phase 1 — API Foundation
- [x] Initialize the project and FastAPI application.
- [x] Configure SQLite and SQLAlchemy.
- [x] Create User and Note database models.
- [x] Configure foreign-key constraints.
- [x] Implement and test database uniqueness constraints.
- [ ] Define Pydantic schemas.
- [ ] Implement basic CRUD API endpoints.

### Phase 2 — Authentication
- [ ] User registration.
- [ ] Secure password hashing.
- [ ] User login.
- [ ] JWT access tokens.
- [ ] Protected API endpoints.

### Phase 3 — Security Controls
- [ ] Enforce resource ownership.
- [ ] Prevent BOLA vulnerabilities.
- [ ] Strengthen input validation.
- [ ] Implement rate limiting.
- [ ] Add security logging.
- [ ] Review SQL injection protections.

### Phase 4 — Testing & Demonstration
- [ ] Write automated tests with Pytest.
- [ ] Test authentication and authorization.
- [ ] Test cross-user access restrictions.
- [ ] Test invalid and malicious inputs.
- [ ] Prepare a final security demonstration.

## Security Objectives

One of the main objectives is preventing Broken Object Level Authorization (BOLA).

For example:

- User A creates a private note.
- User B attempts to access User A's note.
- The API must reject the unauthorized request.

Resource ownership must be determined from the authenticated user's identity, not trusted from client-supplied data.

## Current Development Status

**Current phase:** Phase 1 — API Foundation.

The initial FastAPI application, database configuration, SQLAlchemy models, and database constraint tests have been implemented.

Authentication, API-level CRUD operations, and security controls are still under development.

## Running the Project

Clone the repository:

```bash
git clone https://github.com/Yasine-Msekni/API-Shield.git
cd API-Shield
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the development server:

```bash
uvicorn app.main:app --reload
```

Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## Disclaimer

API Shield is an educational cybersecurity project developed for learning and demonstration purposes. It is not intended for production deployment in its current development state.

---

**Project:** API Shield  
**Repository:** https://github.com/Yasine-Msekni/API-Shield
