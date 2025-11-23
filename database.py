from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# This creates a file named 'security.db' in your project folder
SQLALCHEMY_DATABASE_URL = "sqlite:///./security.db"

# Create the engine
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Create a Session factory (this handles the actual saving/loading)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for our tables
Base = declarative_base()