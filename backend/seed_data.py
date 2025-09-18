import sys
import os
import json
from datetime import datetime

# Add the parent directory to the path so we can import from app
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from app.database import engine, SessionLocal
from app.models.virtue.virtue import Virtue
from app.models.user.user import User
from app.models.scenario.scenario import Scenario
from app.data.virtues.virtue_data import virtue_data

def seed_database():
    db = SessionLocal()
    try:
        # Check if data already exists
        existing_virtues = db.query(Virtue).count()
        if existing_virtues > 0:
            print("Database already has data. Skipping seed.")
            return

        # Seed virtues
        print("Seeding virtues...")
        for virtue in virtue_data:
            db_virtue = Virtue(
                name=virtue["name"],
                description=virtue["description"],
                deficiency=virtue["deficiency"],
                excess=virtue["excess"],
                category=virtue["category"],
                related_virtues=json.dumps(virtue.get("related_virtues", [])),
                literary_references=json.dumps(virtue.get("literary_references", []))
            )
            db.add(db_virtue)
        
        # Seed a test user
        print("Seeding test user...")
        test_user = User(
            email="test@example.com",
            username="testuser",
            hashed_password="hashed_password",  # In production, use proper hashing
            is_active=True
        )
        db.add(test_user)
        
        # Commit changes
        db.commit()
        
        # Now seed some scenarios
        print("Seeding scenarios...")
        virtues = db.query(Virtue).all()
        
        # A scenario for Courage
        courage_virtue = next((v for v in virtues if v.name == "Courage"), None)
        if courage_virtue:
            courage_scenario = Scenario(
                title="Standing Up for What's Right",
                description="A scenario about moral courage in the workplace",
                virtue_id=courage_virtue.id,
                complexity_level=2,
                literary_source="Antigone by Sophocles",
                context="workplace",
                content="""You are working at a company and discover that your supervisor has been altering financial reports to make the company look more profitable than it is. 
                The supervisor asks you to help prepare the next falsified report, implying that refusing could impact your upcoming performance review.
                What do you do?""",
                choices=json.dumps([
                    {
                        "id": "choice1",
                        "text": "Refuse and report the issue to upper management",
                        "virtue_alignment": 4
                    },
                    {
                        "id": "choice2",
                        "text": "Agree to help but secretly gather evidence to report later",
                        "virtue_alignment": 2
                    },
                    {
                        "id": "choice3",
                        "text": "Go along with it to protect your job",
                        "virtue_alignment": -3
                    }
                ]),
                outcomes=json.dumps({
                    "choice1": {
                        "choice_id": "choice1",
                        "text": "You stand your ground and report the issue. There is an investigation, and while it causes temporary tension, your integrity is recognized by the company leadership.",
                        "next_scenario_id": None
                    },
                    "choice2": {
                        "choice_id": "choice2",
                        "text": "You play along temporarily while gathering evidence. The deception weighs on you, but you eventually have enough to make a case. However, your partial involvement complicates the situation.",
                        "next_scenario_id": None
                    },
                    "choice3": {
                        "choice_id": "choice3",
                        "text": "You help falsify the reports. The deception grows, and you become increasingly complicit. Your career advances, but at the cost of your integrity and with constant fear of discovery.",
                        "next_scenario_id": None
                    }
                })
            )
            db.add(courage_scenario)
        
        # A scenario for Justice
        justice_virtue = next((v for v in virtues if v.name == "Justice"), None)
        if justice_virtue:
            justice_scenario = Scenario(
                title="The Merit Promotion",
                description="A scenario about fairness in distributing opportunities",
                virtue_id=justice_virtue.id,
                complexity_level=3,
                literary_source="A Tale of Two Cities by Charles Dickens",
                context="workplace",
                content="""You're a team leader responsible for recommending one team member for a prestigious promotion. 
                Your top-performing employee deserves it on merit, but the CEO's nephew (who is an average performer) has applied and there's implicit pressure to favor him.
                What do you do?""",
                choices=json.dumps([
                    {
                        "id": "choice1",
                        "text": "Recommend the top performer based solely on merit",
                        "virtue_alignment": 5
                    },
                    {
                        "id": "choice2",
                        "text": "Find a compromise by recommending both with different strengths highlighted",
                        "virtue_alignment": 2
                    },
                    {
                        "id": "choice3",
                        "text": "Recommend the CEO's nephew to advance your own career prospects",
                        "virtue_alignment": -4
                    }
                ]),
                outcomes=json.dumps({
                    "choice1": {
                        "choice_id": "choice1",
                        "text": "You recommend the top performer. There's some political fallout, but your team's respect for you increases dramatically, and eventually your integrity is recognized by senior leadership.",
                        "next_scenario_id": None
                    },
                    "choice2": {
                        "choice_id": "choice2",
                        "text": "Your attempt at compromise satisfies no one completely. The top performer feels undervalued, and the CEO suspects you're not a team player. However, you've avoided direct conflict.",
                        "next_scenario_id": None
                    },
                    "choice3": {
                        "choice_id": "choice3",
                        "text": "The CEO's nephew gets the promotion. Your own standing with senior leadership improves, but your team's morale suffers, and the top performer soon leaves for another company.",
                        "next_scenario_id": None
                    }
                })
            )
            db.add(justice_scenario)
        
        # Commit all scenario changes
        db.commit()
        print("Database seeded successfully!")
        
    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()