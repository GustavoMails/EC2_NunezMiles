from sqlmodel import SQLModel, Session, create_engine

# URL de conexion para base de datos local con SQLite
DATABASE_URL = "sqlite:///pokedex.db"

# Crear motor de la base de datos
engine = create_engine(
    DATABASE_URL,
    echo=True
)


def create_db() -> None:
    """Crea todas las tablas de la base de datos 
       a partir de las clases creadas en models"""
    SQLModel.metadata.create_all(engine)


def get_session() -> Session:
    """Entrega con return una sesion activa con la base 
       de datos para realizar consultas o modificaciones"""
    return Session(engine)