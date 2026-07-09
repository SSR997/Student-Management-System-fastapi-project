from sqlalchemy import create_engine,text
from sqlalchemy.orm import sessionmaker
db_url="postgresql+psycopg2://postgres:ssr%40100@localhost:5432/mydb"
engine=create_engine(db_url)
Sessionloacal=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
