import os
import certifi
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()
DATABASE_URL = os.environ["DATABASE_URL"]

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={
        "ssl_ca":certifi.where(),
        "ssl_verify_cert":True,
        "ssl_verify_identity":True,

    }
)

SessionLocal = sessionmaker(bind=engine)

from models import Base
Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    try:
        connection = engine.connect()
        print("Database Connected Successfully!")
        connection.close()
    except Exception as e:
        print(f"Connection Failed: {e}")