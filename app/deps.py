"""Dependency injection module for wiring repository implementations."""
from app.repositories.destinations_repo import InMemoryDestinationRepository

repo = InMemoryDestinationRepository()

def get_repo():
    """Return the global repository instance. Replaceable in tests."""
    return repo
