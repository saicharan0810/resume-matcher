from sqlalchemy import create_engine, Column, Integer, String, Date, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import datetime

SQLALCHEMY_DATABASE_URL = "sqlite:///./applications.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    role = Column(String, index=True)
    company = Column(String, index=True)
    status = Column(String, default="Applied")  # Applied, Interviewing, Offer, Rejected
    date_applied = Column(Date, default=datetime.date.today)
    job_url = Column(String, nullable=True)
    notes = Column(Text, nullable=True)

def init_db():
    Base.metadata.create_all(bind=engine)
