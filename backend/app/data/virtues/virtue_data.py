"""
This file defines the initial dataset of Aristotelian virtues and their literary connections
to be loaded into MongoDB at application startup.
"""

virtue_data = [
    {
        "name": "Courage",
        "description": "The virtue of facing fear and danger appropriately, neither rashly nor cowardly.",
        "deficiency": "Cowardice",
        "excess": "Rashness",
        "category": "Moral Virtue",
        "related_virtues": ["Patience", "Justice"],
        "literary_references": [
            {
                "work": "Antigone",
                "author": "Sophocles",
                "description": "Antigone shows courage in defying Creon's decree not to bury her brother.",
                "key_passages": ["Lines 450-470"],
                "themes": ["Moral courage", "Standing up to authority", "Family loyalty"]
            },
            {
                "work": "To Kill a Mockingbird",
                "author": "Harper Lee",
                "description": "Atticus Finch displays moral courage in defending Tom Robinson.",
                "key_passages": ["Chapter 11"],
                "themes": ["Moral courage", "Justice", "Standing against prejudice"]
            }
        ]
    },
    {
        "name": "Temperance",
        "description": "The virtue of moderation in physical pleasures, particularly food, drink, and sexual activity.",
        "deficiency": "Insensibility",
        "excess": "Self-indulgence",
        "category": "Moral Virtue",
        "related_virtues": ["Modesty", "Prudence"],
        "literary_references": [
            {
                "work": "The Portrait of a Lady",
                "author": "Henry James",
                "description": "Isabel Archer's struggle between desire and restraint exemplifies temperance.",
                "key_passages": ["Chapter 42"],
                "themes": ["Self-restraint", "Desire", "Freedom"]
            },
            {
                "work": "The Great Gatsby",
                "author": "F. Scott Fitzgerald",
                "description": "The novel portrays the consequences of intemperance in the Jazz Age.",
                "key_passages": ["Chapter 3"],
                "themes": ["Excess", "Pleasure", "Social decay"]
            }
        ]
    },
    {
        "name": "Justice",
        "description": "The virtue of giving each person their due and treating others fairly.",
        "deficiency": "Injustice through selfishness",
        "excess": "Injustice through excessive self-sacrifice",
        "category": "Moral Virtue",
        "related_virtues": ["Courage", "Generosity"],
        "literary_references": [
            {
                "work": "A Tale of Two Cities",
                "author": "Charles Dickens",
                "description": "The novel explores justice and injustice during the French Revolution.",
                "key_passages": ["Book 3, Chapter 15"],
                "themes": ["Social justice", "Revolution", "Sacrifice"]
            },
            {
                "work": "Invisible Man",
                "author": "Ralph Ellison",
                "description": "Examines racial injustice and the search for identity in America.",
                "key_passages": ["Chapter 25"],
                "themes": ["Racial justice", "Identity", "Visibility"]
            }
        ]
    },
    {
        "name": "Practical Wisdom",
        "description": "The intellectual virtue of knowing how to apply moral principles in specific situations.",
        "deficiency": "Lack of moral insight",
        "excess": "None (as this is an intellectual virtue)",
        "category": "Intellectual Virtue",
        "related_virtues": ["Justice", "Temperance", "Courage"],
        "literary_references": [
            {
                "work": "The Ambassadors",
                "author": "Henry James",
                "description": "Lambert Strether develops practical wisdom through his experiences in Europe.",
                "key_passages": ["Book 12"],
                "themes": ["Moral perception", "Experience", "Growth"]
            },
            {
                "work": "Middlemarch",
                "author": "George Eliot",
                "description": "Dorothea Brooke's journey toward moral understanding exemplifies practical wisdom.",
                "key_passages": ["Chapter 80-81"],
                "themes": ["Moral growth", "Understanding", "Sympathy"]
            }
        ]
    }
]

# Additional virtues could be added to this dataset