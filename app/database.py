from contextlib import asynccontextmanager
from datetime import datetime

from fastapi import FastAPI
from sqlmodel import Session, SQLModel, create_engine, select

from app.models import Campaign

sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    with Session(engine) as session:
        if not session.exec(select(Campaign)).first():
            session.add_all([
                Campaign(name="Campaign 1", due_date=datetime(2025, 1, 1)),
                Campaign(name="Campaign 2", due_date=datetime(2025, 1, 2)),
                Campaign(name="Campaign 3", due_date=datetime(2025, 1, 3)),
                Campaign(name="Campaign 4", due_date=datetime(2025, 1, 4)),
                Campaign(name="Campaign 5", due_date=datetime(2025, 1, 5)),
                Campaign(name="Campaign 6", due_date=datetime(2025, 1, 6)),
                Campaign(name="Campaign 7", due_date=datetime(2025, 1, 7)),
                Campaign(name="Campaign 8", due_date=datetime(2025, 1, 8)),
                Campaign(name="Campaign 9", due_date=datetime(2025, 1, 9)),
                Campaign(name="Campaign 10", due_date=datetime(2025, 1, 10)),
            ])
            session.commit()
    yield
