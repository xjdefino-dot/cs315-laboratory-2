# db.py
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


DATABASE_URL = "sqlite:///./tasks.db"



engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=True, # Set to True to log raw SQL queries to the terminal
)


Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Model(DeclarativeBase):
    pass


def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()
