from pydantic import ValidationError
from app.schemas import NoteCreate

try:
    note = NoteCreate(
        title="",
        content="Testing Pydantic"
    )
    print("Note created:", note)

except ValidationError as error:
    print("Validation failed!")
    print(error)