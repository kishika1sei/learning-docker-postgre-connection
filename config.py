import os
from urllib.parse import quote_plus
from dotenv import load_dotenv

load_dotenv() # .envを環境変数へ

# DB接続URLを作成する関数
def _buils_database_url_from_parts() -> str:
    user = os.getenv("POSTGRES_USER", "appuser")
    password = os.getenv("POSTGRES_PASSWORD")
    host = os.getenv("POSTGRES_HOST", "db")
    port = os.getenv("POSTGRES_PORT", "5432")
    db_name = os.getenv("POSTGRES_DB", "appdb")
    return f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db_name}"

# 接続URLはDATABASE_URLを優先し、なければ POSTGRE_* から組み立てる
DATABASE_URL = os.getenv("DATABASE_URL") or _buils_database_url_from_parts()

SQLA_ECHO = False
POOL_SIZE = 5
MAX_OVERFLOW = 10
POOL_PRE_PING = True

# config.py の末尾に一時的に
print("DATABASE_URL =", DATABASE_URL)
