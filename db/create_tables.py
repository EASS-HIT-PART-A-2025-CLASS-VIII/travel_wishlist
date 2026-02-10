from .database import Base, engine
from . import models

# This will create all tables defined in models.py that don't exist yet
Base.metadata.create_all(bind=engine)

print("✅ Tables created successfully!")
