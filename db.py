from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "mysql+pymysql://FXiVJHMPE5VBcZD.root:iYm13IRpMxuKvn91@gateway01.ap-southeast-1.prod.aws.tidbcloud.com:4000/test?ssl_verify_cert=true&ssl_verify_identity=true"

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={
        "ssl": {
            "ca": "C:\\Users\\DEll\\Downloads\\isgrootx1.pem"  # ← ssl_ca goes here
        }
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