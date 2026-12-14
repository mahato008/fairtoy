from app.database import Base, engine
from app import models
from sqlalchemy import inspect


def init_db():
    Base.metadata.create_all(bind=engine)

    inspector = inspect(engine)
    tables = inspector.get_table_names()

    print("Database initialized successfully.")
    print(f"Total tables: {len(tables)}")

    for table in tables:
        print(f" - {table}")


if __name__ == "__main__":
    init_db()