from sqlalchemy import func, text
from sqlmodel import Session, select

from models import (
    Region,
    Entrenador,
    Pokemon,
    Tipo,
    PokemonTipo,
    Participacion
)


def pokemon_alto_nivel(session: Session, umbral: int) -> list[Pokemon]:
    """Retorna los Pokémon con nivel mayor o igual a un umbral entregado"""

    statement = (
        select(Pokemon)
        .where(Pokemon.nivel >= umbral)
        .order_by(Pokemon.nivel.desc())
    )

    return list(session.exec(statement).all())


def campeones_por_region(session: Session, nombre_region: str) -> list[Entrenador]:
    """Retorna los entrenadores campeones de una region"""

    statement = (
        select(Entrenador)
        .join(Region)
        .where(
            Region.nombre == nombre_region,
            Entrenador.es_campeon,
        )
    )

    return list(session.exec(statement).all())


def shiny_con_apodo(session: Session) -> list[tuple[str, str, int, str]]:
    """Retorna los Pokemon shiny y su tienen apodo si es que tienen"""
    statement = (
        select(
            Pokemon.nombre,
            Pokemon.apodo,
            Pokemon.nivel,
            Entrenador.nombre,
        )
        .join(Entrenador)
        .where(
            Pokemon.es_shiny,
            Pokemon.apodo.is_not(None),
        )
    )

    return list(session.exec(statement).all())


def promedio_nivel_por_entrenador(session: Session) -> list[tuple[str, float]]:
    """Retorna el promedio de nivel de Pokemon por entrenador"""

    statement = (
        select(
            Entrenador.nombre,
            func.round(func.avg(Pokemon.nivel), 2),
        )
        .join(Pokemon)
        .group_by(Entrenador.id)
        .order_by(func.avg(Pokemon.nivel).desc())
    )

    return list(session.exec(statement).all())


def conteo_pokemon_por_tipo(session: Session) -> list[tuple[str, int]]:
    """Retorna la cantidad de Pokemones por tipo"""

    statement = (
        select(
            Tipo.nombre,
            func.count(PokemonTipo.pokemon_id),
        )
        .join(PokemonTipo)
        .group_by(Tipo.id)
        .order_by(func.count(PokemonTipo.pokemon_id).desc())
    )

    return list(session.exec(statement).all())


def estadisticas_batallas(session: Session) -> list[tuple[str, int, int, int]]:
    """Retorna estadisticas de batallas por entrenador"""

    victorias = func.sum(Participacion.resultado == "victoria")

    derrotas = func.sum(Participacion.resultado == "derrota")

    statement = (
        select(
            Entrenador.nombre,
            func.count(Participacion.batalla_id),
            victorias,
            derrotas,
        )
        .join(Participacion)
        .group_by(Entrenador.id)
        .order_by(
            func.count(Participacion.batalla_id).desc()
        )
    )

    return list(session.exec(statement).all())


def region_mas_insignias(session: Session) -> tuple[str, float]:
    """Retorna la region con mayor promedio de insignias"""

    statement = (
        select(
            Region.nombre,
            func.round(
                func.avg(Entrenador.insignias),
                2,
            ),
        )
        .join(Entrenador)
        .group_by(Region.id)
        .order_by(
            func.avg(Entrenador.insignias).desc(),
            Region.nombre.asc(),
        )
        .limit(1)
    )

    resultado = session.exec(statement).first()

    return resultado


def consulta_libre(session: Session) -> list[dict]:
    """
    Retorna el Pokémon de mayor nivel de cada entrenador

    Utiliza una subconsulta para comparar
    el nivel de cada Pokemon con el nivel maximo de los
    Pokemon pertenecientes al mismo entrenador
    """

    sql = text("""
        SELECT
            e.nombre AS entrenador,
            p.nombre AS pokemon,
            p.nivel AS nivel
        FROM pokemon p
        JOIN entrenador e
            ON p.entrenador_id = e.id
        WHERE p.nivel = (
            SELECT MAX(p2.nivel)
            FROM pokemon p2
            WHERE p2.entrenador_id = p.entrenador_id
        )
        ORDER BY p.nivel DESC
    """)

    resultado = session.exec(sql)

    return [
        dict(fila._mapping)
        for fila in resultado
    ]