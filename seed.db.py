
from app.database import SessionLocal
from app.models import User

db = SessionLocal()

try:
    users = [
        User(
            username="Raigo",
            email="7assen69@example.com",
            hashed_password="temporary_hash"
        ),
        User(
            username="Alice",
            email="alice@example.com",
            hashed_password="temporary_hash"
        )
    ]

    db.add_all(users)
    db.commit()

    print("Test users created!")

finally:
    db.close()
