import os
from sqlalchemy import create_engine

DB_HOST = os.getenv('DB_HOST', 'postgres_db')
DB_PORT = os.getenv('DB_PORT', '5432')
DB_NAME = os.getenv('DB_NAME', 'bookstore')
DB_USER = os.getenv('DB_USER', 'bookstore_app')
DB_PASS = os.getenv('DB_PASS', 'app_pass')

DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(DATABASE_URL, pool_pre_ping=True, future=True)
