from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv
from pymongo import MongoClient

# Load environment variables
load_dotenv()

# For development, use SQLite instead of PostgreSQL
SQLALCHEMY_DATABASE_URL = os.getenv(
    "DATABASE_URL", "sqlite:///./virtue_ethics_ai.db"
)

# Create SQLite engine - connect_args is needed only for SQLite
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# MongoDB Configuration - Comment this out if you don't have MongoDB set up
# MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017/")
# mongo_client = MongoClient(MONGO_URL)
# mongo_db = mongo_client["virtue_ethics_ai"]

# For development, use a dictionary instead of MongoDB
mongo_db = {
    "scenarios": [],
    "literature": [],
    "virtues": []
}

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Mock MongoDB collections for development
class MockCollection:
    def __init__(self, name):
        self.name = name
        self.data = []
    
    def insert_one(self, document):
        self.data.append(document)
        return type('obj', (object,), {'inserted_id': len(self.data)})
    
    def find(self, query=None):
        return self.data
    
    def find_one(self, query):
        for item in self.data:
            match = True
            if query:
                for key, value in query.items():
                    if key not in item or item[key] != value:
                        match = False
                        break
            if match:
                return item
        return None

# Mock MongoDB collections
scenarios_collection = MockCollection("scenarios")
literature_collection = MockCollection("literature")
virtues_collection = MockCollection("virtues")