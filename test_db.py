from app.database import SessionLocal
from app.models import User, Note
from sqlalchemy import exists

db = SessionLocal()

try:
    saved_user = db.query(User).filter(
        User.username == "Raigo"
    ).first()

    if saved_user is None:
        print("Raigo not found.")

    else:
        alice = db.query(User).filter(
            User.username == "Alice"
        ).first()

        if alice is None:
            alice = User(
                username="Alice",
                email="alice@example.com",
                hashed_password="temporary_hash"
            )

            db.add(alice)
            db.commit()
            db.refresh(alice)

            print("Alice created!")

        print("Alice ID:", alice.id)

        content_to_add = "Learning SQLAlchemy is interesting."

        for user in [saved_user, alice]:

            duplicate_exists = db.query(
                exists().where(
                    Note.owner_id == user.id,
                    Note.content == content_to_add
                )
            ).scalar()

            if not duplicate_exists:
                print(f"No duplicate for {user.username}. Creating note.")

                new_note = Note(
                    title="Duplicate test",
                    content=content_to_add,
                    owner_id=user.id
                )

                db.add(new_note)
                db.commit()
                db.refresh(new_note)

                print("Created note ID:", new_note.id)

            else:
                print(f"{user.username} already has this note.")

        for user in [saved_user, alice]:

            user_notes = db.query(Note).filter(
                Note.owner_id == user.id
            ).all()

            print(f"\n{user.username}'s notes:")

            for note in user_notes:
                print(
                    "ID:", note.id,
                    "| Title:", note.title,
                    "| Content:", note.content
                )

finally:
    db.close()
