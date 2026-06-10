from sqlmodel import Session
from database import create_db, engine
from seed import seed_db
from queries import (
    pokemon_alto_nivel,
    campeones_por_region,
    shiny_con_apodo,
    promedio_nivel_por_entrenador,
    conteo_pokemon_por_tipo,
    estadisticas_batallas,
    region_mas_insignias,
    consulta_libre
)


def main() -> None:
    # Crear base de datos y tablas
    create_db()
    # Agregar datos de prueba en la base de datos
    seed_db()

    # Abrir una sesion para realizar consultas
    with Session(engine) as session:
        # Consulta N1: Pokemones de nivel mayor o igual a 70
        umbral = 70
        print(f"\n=== POKEMONES  NIVEL DE NIVEL MAYOR O IGUAL A {umbral} ===")
        for pokemon in pokemon_alto_nivel(session, umbral):
            if(pokemon.apodo): 
                apodo = pokemon.apodo
            else: 
                apodo = "No tiene apodo"
            print(f"{pokemon.nombre}, {pokemon.nivel}, {apodo}")

        # Consulta N2: Campeones de la region Kanto
        region = "Kanto"
        print(f"\n=== CAMPEONES DE LA REGION {region} ===")
        for entrenador in campeones_por_region(session, region):
            print(f"Entrenador: {entrenador.nombre}, Insignias: {entrenador.insignias}")

        # Consulta N3: Pokemones shiny y si tienen apodo
        print("\n=== POKEMONES SHINY ===")
        for nombre, apodo, nivel, entrenador in shiny_con_apodo(session):
            print(f"{nombre}, Apodo: {apodo}, Nivel: {nivel}, Entrenador: {entrenador}")

        # Consulta N4: Promedio de nivel de los pokemones por entrenador
        print("\n=== PROMEDIO DE NIVEL POKEMON POR ENTRENADOR ===")
        for nombre, promedio in promedio_nivel_por_entrenador(session):
            print(f"{nombre}, Promedio nivel de pokemon: {promedio}")

        # Consulta N5: Conteo de pokemones por tipo
        print("\n=== CANTIDAD DE POKEMONES POR TIPO ===")
        for tipo, cantidad in conteo_pokemon_por_tipo(session):
            print(f"Tipo: {tipo}, Cantidad: {cantidad}")    

        # Consulta N6: Estadisticas de batallas de entrenadores
        print("\n=== ESTADISTICAS DE BATALLAS DE ENTRENADORES ===")
        for nombre, total, victorias, derrotas in estadisticas_batallas(session):
            print(f"{nombre}, Batallas: {total}, Victorias: {victorias}, Derrotas: {derrotas}")

        # Consulta N7: Region con el mayor promedio de insignias
        print("\n=== REGIÓN CON MAYOR PROMEDIO DE INSIGNIAS ===")
        resultado = region_mas_insignias(session)
        if resultado:
            region, promedio = resultado
            print(f"{region}, Promedio de insignias: {promedio}")

        # Consulta N8 (libre): Pokemones de mayor nivel de cada entrenador
        print("\n=== POKEMON DE MAYOR NIVEL DE CADA ENTRENADOR ===")
        for fila in consulta_libre(session):
            print(f"{fila['entrenador']}, Pokemon: {fila['pokemon']}, Nivel: {fila['nivel']}")
            
    print("Fin de ejecución")

# Iniciar programa main
if __name__ == "__main__":
    main()