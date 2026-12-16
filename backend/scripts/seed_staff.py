from app.core.config import settings
from app.core.security import hash_password
from app.db.session import SessionLocal
from app.repositories.staff_repo import (
    create_staff,
    get_staff_by_email,
)


def seed_staff() -> None:
    staff_accounts = [
        (
            settings.STAFF_1_EMAIL,
            settings.STAFF_1_NAME,
            settings.STAFF_1_PASSWORD,
        ),
        (
            settings.STAFF_2_EMAIL,
            settings.STAFF_2_NAME,
            settings.STAFF_2_PASSWORD,
        ),
    ]

    for email, name, password in staff_accounts:
        if not email or not name or not password:
            raise ValueError("Configure both staff accounts in your .env file.")

    db = SessionLocal()

    try:
        for email, name, password in staff_accounts:
            normalized_email = email.strip().lower()

            existing_staff = get_staff_by_email(
                db,
                normalized_email,
            )

            if existing_staff:
                print(f"Staff account already exists: {normalized_email}")
                continue

            create_staff(
                db=db,
                email=normalized_email,
                full_name=name.strip(),
                hashed_password=hash_password(password),
            )

            print(f"Created staff account: {normalized_email}")

    finally:
        db.close()


if __name__ == "__main__":
    seed_staff()
