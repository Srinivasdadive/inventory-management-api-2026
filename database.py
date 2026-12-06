from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker
from sqlalchemy.engine import URL

connection_URL=URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="srinu123D@",
    host="localhost",
    port=3306,
    database="inventory_db"
)
engine=create_engine(connection_URL)
SessionLocal=sessionmaker(bind=engine)
Base=declarative_base()

def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()