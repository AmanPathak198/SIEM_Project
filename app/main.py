from app.database.db import Base, engine
from app.database import models
def main():
    Base.metadata.create_all(bind=engine)
    print("================================")
    print("SIEM - Log Analysis Application")
    print("================================")
    print("Application initialized!")
    print("Environment is ready.")


if __name__ == "__main__":
    main()