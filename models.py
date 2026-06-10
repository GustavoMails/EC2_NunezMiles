from typing import Optional

from sqlmodel import Field, Relationship, SQLModel


##### -------------------------------------------------
### TABLAS ASOCIATIVAS
# Pokemon N --> M Tipo
class PokemonTipo(SQLModel, table=True):
    pokemon_id: Optional[int] = Field(
        default=None,
        foreign_key="pokemon.id",
        primary_key=True,
    )

    tipo_id: Optional[int] = Field(
        default=None,
        foreign_key="tipo.id",
        primary_key=True,
    )

# Batallas N --> M entrenadores
class Participacion(SQLModel, table=True):
    entrenador_id: Optional[int] = Field(
        default=None,
        foreign_key="entrenador.id",
        primary_key=True,
    )

    batalla_id: Optional[int] = Field(
        default=None,
        foreign_key="batalla.id",
        primary_key=True,
    )

    resultado: str


##### -------------------------------------------------
### REGION


class Region(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    nombre: str = Field(unique=True)
    generacion: int

    descripcion: Optional[str] = None

    entrenadores: list["Entrenador"] = Relationship(
        back_populates="region"
    )


##### -------------------------------------------------
### ENTRENADOR
 

class Entrenador(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    nombre: str
    edad: int
    insignias: int

    es_campeon: Optional[bool] = None

    region_id: int = Field(
        foreign_key="region.id"
    )

    region: Optional[Region] = Relationship(
        back_populates="entrenadores"
    )

    pokemones: list["Pokemon"] = Relationship(
        back_populates="entrenador"
    )

    batallas: list["Batalla"] = Relationship(
        back_populates="entrenadores",
        link_model=Participacion,
    )


##### -------------------------------------------------
### POKEMON


class Pokemon(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    nombre: str
    nivel: int
    puntos_vida: int

    es_shiny: Optional[bool] = False
    apodo: Optional[str] = None

    entrenador_id: int = Field(
        foreign_key="entrenador.id"
    )

    entrenador: Optional[Entrenador] = Relationship(
        back_populates="pokemones"
    )

    tipos: list["Tipo"] = Relationship(
        back_populates="pokemones",
        link_model=PokemonTipo,
    )


##### -------------------------------------------------
### TIPO


class Tipo(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    nombre: str = Field(unique=True)

    color_hex: Optional[str] = None

    pokemones: list[Pokemon] = Relationship(
        back_populates="tipos",
        link_model=PokemonTipo,
    )


##### -------------------------------------------------
### BATALLA

class Batalla(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    fecha: str
    lugar: str
    rondas: int

    ganador_id: Optional[int] = Field(
        default=None,
        foreign_key="entrenador.id",
    )

    entrenadores: list[Entrenador] = Relationship(
        back_populates="batallas",
        link_model=Participacion,
    )
