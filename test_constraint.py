
from app.database import SessionLocal
from app.models import Note
from sqlalchemy.exc import IntegrityError

db = SessionLocal()

try:
    duplicate_note = Note(
        title="Constraint test",
        content="Learning SQLAlchemy is interesting.",
        owner_id=1
    )

    db.add(duplicate_note)

    try:
        db.commit()
        print("ERROR: Duplicate was accepted!")

    except IntegrityError:
        db.rollback()
        print("SUCCESS: Database rejected the duplicate!")

finally:
    db.close()
