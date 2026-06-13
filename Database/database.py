
import os
from urllib.parse import quote_plus
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

load_dotenv()

DATABASE_URL=(
    f"postgresql+psycopg2://{os.getenv('DATABASE_USER')}:"
    f"{quote_plus(os.getenv('DATABASE_PASSWARD'))}@"
    f"{os.getenv('DATABASE_HOST')}:"
    f"{os.getenv('DATABASE_PORT')}/"
    f"{os.getenv('DATABASE_NAME')}"
)

print(DATABASE_URL)

# create the SQLALCHEMY ENGINE 
engine= create_engine(DATABASE_URL)


# Create a session factory
SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base=declarative_base()



# Dependency : provides a DB session per request, then closes it automatically

def get_db():

    db=SessionLocal()

    try:
        yield db
    finally:
        db.close()

# print(get_db())

