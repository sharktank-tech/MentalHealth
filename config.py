import os
from dotenv import load_dotenv

load_dotenv()

# Obter URL do banco de dados
_db_url = os.getenv("DATABASE_URL")
if _db_url:
    _db_url = _db_url.replace("?pgbouncer=true", "")
    if _db_url.startswith("postgresql://"):
        _db_url = _db_url.replace("postgresql://", "postgresql+psycopg2://", 1)
elif os.getenv("VERCEL"):
    raise ValueError(
        "A variável de ambiente DATABASE_URL não está configurada na Vercel. "
        "Adicione-a nas configurações do projeto."
    )
else:
    _db_url = "sqlite:///mentalhealth.db"


class Config:
    #
    # ==== Flask =====
    SECRET_KEY = os.getenv("FLASK_SECRET_KEY", "dev-secret")

    # ==== Banco de Dados =====
    SQLALCHEMY_DATABASE_URI = _db_url
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # ==== Caminho das pastas =====
    FLASHCARDS = os.getenv("FLASK_FLASHCARDS", "True")
    WORD_LISTS = os.path.join(os.getcwd(), "word_lists")
    TYPING_TEXTS =  os.path.join(os.getcwd(), "typing_texts")