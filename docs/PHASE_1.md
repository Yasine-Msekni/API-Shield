# API Shield — Phase 1 Technical Documentation

## 1. Phase overview

**Phase:** 1 — API Foundation  
**Status:** Implemented; authentication and authorization are out of scope for this phase.

The objective of Phase 1 was to establish the application's basic architecture, database layer, data models, request/response schemas, and working note CRUD endpoints.

This phase provides a functional foundation for the later authentication and security work. It does not claim that the API is already secure for multiple users.

## 2. Technology and architecture

| Component | Technology | Responsibility |
|---|---|---|
| Application framework | FastAPI | Defines HTTP routes and API behavior |
| ASGI server | Uvicorn | Runs the FastAPI application |
| ORM | SQLAlchemy | Maps Python model classes to database tables |
| Database | SQLite | Persists users and notes |
| Validation | Pydantic | Validates request bodies and serializes responses |

Main application files:

- `app/main.py`: FastAPI application, database dependency, health check, and note endpoints.
- `app/database.py`: SQLite engine, SQLAlchemy declarative base, session factory, and foreign-key configuration.
- `app/models.py`: database table models and integrity constraints.
- `app/schemas.py`: Pydantic request and response schemas.

## 3. Database configuration

The database URL is:

```python
DATABASE_URL = "sqlite:///./api_shield.db"
```

The SQLAlchemy engine manages database connectivity. `SessionLocal` is a session factory; each request that depends on `get_db()` receives a session created from that factory.

The `get_db()` dependency in `app/main.py`:

1. Creates a database session.
2. Yields it to the endpoint.
3. Closes it in a `finally` block after the request.

SQLite foreign-key enforcement is enabled with the connection event listener in `app/database.py`, which executes:

```sql
PRAGMA foreign_keys=ON;
```

This is important because SQLite does not enforce foreign-key constraints by default.

## 4. Database models

### User table

The `User` model maps to the `users` table.

| Column | Type / rule | Purpose |
|---|---|---|
| `id` | Integer primary key | Identifies a user |
| `username` | String(50), unique, not null | User's username |
| `email` | String(255), unique, not null | User's email |
| `hashed_password` | String(255), not null | Intended storage for a password hash |

The model defines a password-hash storage field, but Phase 1 does not yet implement password hashing, registration, or login.

### Note table

The `Note` model maps to the `notes` table.

| Column | Type / rule | Purpose |
|---|---|---|
| `id` | Integer primary key | Identifies a note |
| `title` | String(200), not null | Note title |
| `content` | Text, not null | Note content |
| `owner_id` | Foreign key to `users.id`, not null | Associates a note with a user |

### Integrity constraints

- Username values must be unique.
- Email values must be unique.
- Every note's `owner_id` must reference an existing user when SQLite foreign-key enforcement is active.
- A composite unique constraint on `(owner_id, content)` prevents the same owner from storing two notes with identical content.
- Different owners may store notes with identical content.

These are database integrity rules. They do not determine whether the current API requester is authorized to access a note.

## 5. Pydantic schemas

The schemas in `app/schemas.py` define the API's data contracts.

### `NoteCreate`

Used for note creation requests:

- `title` must be a string with at least 1 and at most 200 characters.
- `content` must be a string with at least 1 character.
- `extra="forbid"` rejects fields not defined by the schema, including a client-supplied `owner_id`.

### `NoteUpdate`

Uses the same required title and content validation rules for updates. Both fields are required; this is a full update operation, not a partial PATCH operation.

### `NoteResponse`

Defines the fields returned for a note: `id`, `title`, `content`, and `owner_id`.

Its `from_attributes=True` configuration allows Pydantic to serialize values from SQLAlchemy model attributes.

FastAPI automatically returns HTTP 422 when request-body validation fails.

## 6. Implemented API endpoints

| Method | Route | Behavior |
|---|---|---|
| GET | `/health` | Returns a health status and project name |
| POST | `/notes` | Validates and inserts a note |
| GET | `/notes` | Retrieves the notes currently in the database |
| PUT | `/notes/{note_id}` | Finds and updates an existing note |
| DELETE | `/notes/{note_id}` | Finds and deletes an existing note |

### Create note

The POST endpoint:

1. Receives a `NoteCreate` request body.
2. Builds a SQLAlchemy `Note` object.
3. Adds it to the session.
4. Commits the transaction.
5. Refreshes the object to retrieve persisted values, including its generated ID.
6. Returns it using `NoteResponse`.

**Current limitation:** the implementation assigns `owner_id=1` directly. This is temporary development behavior, not an authenticated ownership mechanism.

### List notes

The GET endpoint queries all rows in the `notes` table and returns them. It currently does not filter by owner.

### Update note

The PUT endpoint looks up a note by its ID. If no note exists, it raises HTTP 404. Otherwise, it updates the title and content, commits the transaction, refreshes the object, and returns it.

### Delete note

The DELETE endpoint looks up a note by ID. If no note exists, it raises HTTP 404. Otherwise, it deletes the row and commits the transaction.

## 7. Phase 1 verification

The following behaviors were manually exercised during development using the FastAPI interactive documentation at `/docs`:

- Health endpoint returned a healthy status.
- POST created notes and returned their generated IDs.
- GET returned the stored notes.
- PUT modified an existing note.
- DELETE removed an existing note.
- Updating or deleting a nonexistent note returned HTTP 404.
- An empty title was rejected by Pydantic with HTTP 422.
- Database uniqueness behavior was checked with local test data and a constraint test.
- The schema validation script `test_schema.py` demonstrated rejection of an empty title.

These are manual development checks and a small validation script. A complete pytest suite has not yet been established.

## 8. Known limitations and security implications

The Phase 1 API is **not secure for multi-user use yet**:

1. There is no user registration or login.
2. There is no password hashing implementation or authentication token.
3. POST assigns every created note to the hardcoded user ID `1`.
4. GET returns all notes without filtering by owner.
5. PUT and DELETE do not verify that the requester owns the selected note.
6. Therefore, object-level authorization and BOLA prevention are not implemented.
7. The database foreign key ensures that an owner ID refers to an existing user; it does not prove that the requester is that user.

These limitations are explicitly carried forward into the next phases.

## 9. Phase 1 completion summary

Phase 1 established:

- A running FastAPI application.
- SQLite connectivity through SQLAlchemy.
- User and Note database models.
- Foreign-key and uniqueness constraints.
- Pydantic request and response schemas.
- Basic note creation, listing, updating, and deletion.
- Manual verification of core CRUD behavior and selected error cases.

**Next:** Phase 2 — Authentication, including password hashing, registration, login, JWT access tokens, and protected endpoints.
