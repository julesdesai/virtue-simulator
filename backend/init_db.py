import sys
import os

# Add the parent directory to the path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import Base, engine
# Import all models to make sure they're registered with Base.metadata
from app.models import User, Virtue, Scenario, ScenarioResponse, Progress, Insight

def init_db():
    print("Creating database tables...")
    print(f"Database URL: {engine.url}")
    # List all tables that will be created
    print("Tables to be created:")
    for table in Base.metadata.sorted_tables:
        print(f" - {table.name}")
    
    # Create tables
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully.")

if __name__ == "__main__":
    init_db()