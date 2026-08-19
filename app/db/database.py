from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine
from app.core.config import settings

URL_DATABASE = "mysql+pymysql://root:Son2006@127.0.0.1:3306/marketing_db"

engine = create_engine(settings.DATABASE_URL, echo=True)

Base = declarative_base()

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

def get_database():
    db = SessionLocal()
    try: 
        yield db
    finally:
        db.close()