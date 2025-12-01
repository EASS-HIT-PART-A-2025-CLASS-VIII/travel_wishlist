from app.repositories.destinations_repo import InMemoryDestinationRepository

repo = InMemoryDestinationRepository()

def get_repo():
    return repo
