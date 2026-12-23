


from sqlalchemy import create_engine,URL
from sqlalchemy.orm import sessionmaker
db_url=URL.create(
    "postgresql+psycopg2",
    username="postgres",
    password="post@123",
    host="localhost",
    port=5432,
    database="crud"
)
engine=create_engine(db_url)
session=sessionmaker(autocommit=False, autoflush=False,bind=engine)
