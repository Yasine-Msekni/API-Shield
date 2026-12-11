# API Shield — Development Log

> A chronological record of the development journey behind API Shield: the decisions, implementations, challenges, and lessons learned along the way.

## Introduction

API Shield is a cybersecurity-focused project built to explore secure REST API development.

The objective is to create a notes-management API where users can authenticate and manage their own private data, while preventing unauthorized access to other users' resources.

This document records the project's development milestones, including the reasoning behind technical decisions and the concepts learned throughout the process.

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
- `models.py` — initial SQLAlchemy database models.

Configured SQLite as the project's database engine and introduced SQLAlchemy's declarative ORM system.

Established the foundation for database sessions using `sessionmaker` and a shared declarative `Base` class.

### What I learned

- The difference between a database, SQL, SQLite, and SQLAlchemy.
- How an ORM maps Python classes to database tables.
- What an SQLAlchemy engine actually does.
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

Introduced two main database entities:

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

Introduced a composite uniqueness constraint on the `notes` table:

`UNIQUE(owner_id, content)`

This allows different users to create notes with identical content, while preventing the same user from storing duplicate note content.

The milestone also included database configuration changes and a helper script for creating local test data.

### What I learned

- Primary keys and foreign keys.
- How database relationships are represented.
- The difference between application-level validation and database-level constraints.
- How composite uniqueness constraints work.
- Why database integrity should not depend exclusively on Python code.
- How `IntegrityError` can be handled when a database constraint is violated.
- Why failed transactions require a rollback.

### Outcome

The database gained a defined user-and-note structure with integrity rules enforced by SQLite.

---

## Milestone 4 — Repository Hygiene

**Commit:** `e6011f9` — Update gitignore for local database files

### Objective

Prevent local development data from being accidentally uploaded to the remote repository.

### Implementation

Updated `.gitignore` to exclude the local SQLite database file.

This keeps the development database on the local machine instead of treating it as part of the project's source code.

### What I learned

- The purpose of `.gitignore`.
- The difference between tracked and untracked files.
- Why local databases and development artifacts should not automatically be committed.
- How to verify whether Git is ignoring a file.

### Outcome

The repository became cleaner, separating application source code from local development data.

---

## Current Development Status

**Current phase:** Phase 1 — API Foundation

### Completed foundations

- FastAPI application initialization.
- SQLite database configuration.
- SQLAlchemy ORM setup.
- User and Note database models.
- Foreign-key enforcement.
- Composite uniqueness constraints.
- GitHub repository and dependency tracking.

### Remaining work

- Pydantic schemas.
- Actual CRUD API endpoints.
- Authentication and JWT.
- Authorization and BOLA prevention.
- Security controls.
- Automated testing and final demonstration.

---

## Development Philosophy

API Shield is being developed incrementally.

The objective is not simply to produce working code, but to understand the architecture, the reasoning behind each implementation, and the security implications of every design decision.

Each milestone should contribute something meaningful to the project and to the developer's understanding of secure API development.

**The journey matters as much as the final implementation.**
