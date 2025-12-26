from sqlalchemy import create_engine

DB_USER = "postgres"
DB_PASSWORD = "Miraflores01!" \
""
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "data_engineering"

engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

try:
    with engine.connect() as connection:
        print("✅ Connected successfully to PostgreSQL!")
except Exception as e:
    print("❌ Connection failed")
    print(e)
