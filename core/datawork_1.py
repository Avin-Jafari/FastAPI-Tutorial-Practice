from sqlalchemy import create_engine,String,Integer,Column
from sqlalchemy.orm import sessionmaker , declarative_base
#this is because we are using mysql database not sqlite database :
SQL_ALCHEMY_DATABASE_URL = "mysql+pymysql://root:9128787787Aj@localhost:3306/fastapi_db"

engine = create_engine(SQL_ALCHEMY_DATABASE_URL)

#for sqllite : SQL_ALCHEMY_DATABASE_URL = "sqlite:///./sqlite.db"
#engine = create_engine(SQL_ALCHEMY_DATABASE_URL)
#SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#create base class for declaring tables :
Base = declarative_base()


class User(Base) : 
    __tablename__ = "users"
    id = Column(Integer,primary_key = True,autoincrement=True)
    first_name = Column(String(30))
    last_name = Column(String(30))
    age = Column(Integer)
    def __repr__(self):
        return f"User (id = {self.id} ,first_name = {self.first_name} and last_name = {self.last_name})"

    
#to create tables and datebase:
Base.metadata.create_all(engine)