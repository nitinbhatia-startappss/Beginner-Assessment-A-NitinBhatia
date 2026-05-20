from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=".env")

hostname = os.getenv('db_hostname')
username = os.getenv('db_username')
pwd      = os.getenv('db_pwd')
database = os.getenv('db_database')
port_id  = os.getenv('db_port_id')

engine = create_engine(
    f"postgresql+psycopg2://{username}:{pwd}@{hostname}:{port_id}/{database}"
)

def get_connection():
    return engine.connect()