from .database import engine, Base
from . import models


def init():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init()
