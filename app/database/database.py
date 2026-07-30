from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "mysql+pymysql://root:Geetha%40123@localhost:3306/new_schema"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)