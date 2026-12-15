# API Shield — Development Log

> A chronological record of the development journey behind API Shield: the decisions, implementations, challenges, and lessons learned along the way.

## Introduction

API Shield is a cybersecurity-focused project hosted and supervised by SECURENTS ENET'com. Its objective is to build a notes-management REST API where users can eventually authenticate and manage their own data while preventing unauthorized access to other users' resources.

This log records the project's development milestones, technical decisions, challenges, and lessons learned.

---

## Milestone 1 — Project Initialization

**Commit:** `58f2676` — Initial API Shield application setup

### Objective

Establish the initial project structure and create the foundation for the API.

### Implementation

- Initialized the Git repository.
- Created the `app` Python package.
- Created the initial `main.py` application entry point.
- Configured FastAPI with basic project metadata.
- Added the initial `.gitignore`.
- Generated `requirements.txt` to track dependencies.

The initial application included a health-check endpoint to verify that the API was running correctly.

### What I learned

- How Python packages and modules are structured.
- How FastAPI applications are initialized.
- The relationship between Uvicorn and FastAPI.
- How Git tracks project files and dependencies.

### Outcome

A functioning FastAPI application with a clean initial project structure.

---

## Milestone 2 — Database Foundation

**Commit:** `b4c6b39` — Added the database files inside /app

### Objective

Introduce persistent data storage and establish the database layer needed for users and notes.

### Implementation

Created two fundamental files:

- `database.py` — database connection configuration and session management.
- `models.py` — SQLAlchemy database models.

Configured SQLite as the project's database engine and introduced SQLAlchemy's declarative ORM system. Established database sessions using `sessionmaker` and a shared declarative `Base` class.

### What I learned

- The difference between a database, SQL, SQLite, and SQLAlchemy.
- How an ORM maps Python classes to database tables.
- What an SQLAlchemy engine does.
- The difference between a session factory and an actual database session.
- How database models represent persistent data.

### Outcome

The project gained its first database layer, allowing Python code to interact with SQLite through SQLAlchemy.

---

## Milestone 3 — Data Models and Integrity Constraints

**Commit:** `374ad2b` — Implement database models and integrity constraints

### Objective

Define the core data structure of API Shield and introduce database-level rules to protect data consistency.

### Implementation

Introduced two main database entities.

**User**

- Primary key (`id`).
- Unique username.
- Unique email.
- Hashed-password storage field.

**Note**

- Primary key (`id`).
- Title.
- Content.
- Foreign key (`owner_id`) referencing the user who owns the note.

Introduced a composite uniqueness constraint on the notes table:

`UNIQUE(owner_id, content)`

This allows different users to create notes with identical content, while preventing the same user from storing duplicate note content.

SQLite foreign-key enforcement was enabled through a connection event listener that executes `PRAGMA foreign_keys=ON`.

The milestone also included local test data and checks for database integrity behavior.

### What I learned

- Primary keys and foreign keys.
- How database relationships are represented.
- The difference between application-level validation and database-level constraints.
- How composite uniqueness constraints work.
- Why database integrity should not depend exclusively on Python code.
- How `IntegrityError` can be handled when a database constraint is violated.
- Why failed transactions require a rollback.
- Why SQLite foreign-key enforcement must be enabled explicitly.

### Outcome

The database gained a defined user-and-note structure with integrity rules enforced by SQLite.

---

## Milestone 4 — Repository Hygiene

**Commit:** `e6011f9` — Update gitignore for local database files

### Objective

Prevent local development data and credentials from being accidentally uploaded to the remote repository.

### Implementation

Updated `.gitignore` to exclude local SQLite database files, the Python virtual environment, generated Python files, environment files, and local credentials such as `token.txt`.

### What I learned

- The purpose of `.gitignore`.
- The difference between tracked and untracked files.
- Why local databases, credentials, and development artifacts should not automatically be committed.
- How to verify whether Git is ignoring a file.

### Outcome

The repository became cleaner, separating application source code from local development data and secrets.

---

## Milestone 5 — Pydantic Schemas and Request Validation

### Objective

Define clear input and output contracts for the notes API and validate incoming data before it reaches the database layer.

### Implementation

Created `app/schemas.py` with three schemas:

- `NoteCreate` for note creation requests.
- `NoteUpdate` for note update requests.
- `NoteResponse` for serialized note responses.

The create and update schemas require a title between 1 and 200 characters and content with at least one character. Both use `ConfigDict(extra="forbid")` to reject unexpected request fields.

The response schema uses `ConfigDict(from_attributes=True)` so Pydantic can read values from SQLAlchemy model objects.

Added `test_schema.py` as a small script to demonstrate validation failure for an empty title.

### What I learned

- The difference between a database model and an API schema.
- How Pydantic validates request data.
- How `Field` applies length constraints.
- Why unexpected fields should be rejected when they are not part of the request contract.
- How `from_attributes=True` supports serialization from ORM objects.
- How FastAPI reports request validation errors with HTTP 422.

### Outcome

The API gained explicit request and response schemas, separating external API data from database model definitions.

---

## Milestone 6 — Basic Note CRUD Endpoints

### Objective

Connect the FastAPI routes to the database and implement the basic note lifecycle.

### Implementation

Updated `app/main.py` to:

- Import the SQLAlchemy session and Note model.
- Define a `get_db()` dependency that creates a session and closes it in a `finally` block.
- Add a POST endpoint to create notes.
- Add a GET endpoint to list notes.
- Add a PUT endpoint to update a note by ID.
- Add a DELETE endpoint to delete a note by ID.
- Use Pydantic response models for note responses.
- Return HTTP 404 when an update or deletion targets a nonexistent note.

### Verification

The endpoints were manually exercised through FastAPI's interactive API documentation:

- Notes were created and appeared in the list response.
- An existing note was updated.
- A note was deleted and no longer appeared in the list.
- Updating or deleting a nonexistent note returned HTTP 404.
- An empty title was rejected with HTTP 422.

These were manual functional checks. A complete automated pytest suite remains future work.

### What I learned

- How FastAPI dependencies provide a database session to an endpoint.
- How SQLAlchemy sessions add, query, update, delete, commit, refresh, and close database objects.
- The role of HTTP methods POST, GET, PUT, and DELETE.
- How response models control the API's output format.
- The difference between a validation error and a resource-not-found error.

### Outcome

API Shield gained a working baseline for creating, listing, updating, and deleting notes.

### Known limitations

The CRUD implementation is intentionally not yet protected by authentication or authorization:

- Note creation currently assigns `owner_id=1` directly.
- The list endpoint returns notes across all owners.
- Update and delete endpoints do not verify note ownership.
- No login, JWT authentication, or BOLA prevention is implemented yet.

These are not claims of completed security functionality. They are the next stages of development.

---

## Phase 1 — Current Status

**Status:** API Foundation implemented.

### Completed

- FastAPI application initialization and health check.
- SQLite database configuration.
- SQLAlchemy ORM setup and session dependency.
- User and Note models.
- Foreign-key enforcement.
- Unique username and email constraints.
- Composite note uniqueness constraint.
- Pydantic request and response schemas.
- Basic note CRUD endpoints.
- Manual verification of core CRUD behavior and selected error cases.

### Remaining phases

- **Phase 2 — Authentication:** registration, password hashing, login, JWT tokens, and protected routes.
- **Phase 3 — Security Controls:** ownership enforcement, BOLA prevention, stronger validation, rate limiting, and security logging.
- **Phase 4 — Testing and Demonstration:** automated tests, negative security tests, cross-user access tests, and final demonstration.

For the detailed Phase 1 implementation reference, see [PHASE_1.md](PHASE_1.md).

---

## Development Philosophy

API Shield is being developed incrementally.

The objective is not simply to produce working code, but to understand the architecture, the reasoning behind each implementation, and the security implications of every design decision.

Each milestone should contribute something meaningful to the project and to the developer's understanding of secure API development.

**The journey matters as much as the final implementation.**
