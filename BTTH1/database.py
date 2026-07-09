from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DB_URL = "mysql+pymysql://root:10012007NHAN@localhost:3306/restaurants"

engine = create_engine(DB_URL)
Base = declarative_base()

LocalSession = sessionmaker(
    autoflush=False,
    bind=engine,
    expire_on_commit=False,
    autocommit=False
)

def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()