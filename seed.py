from sqlmodel import select
from database import get_session
from models import Region, Tipo, Entrenador, Pokemon, PokemonTipo, Batalla, Participacion


def seed_db() -> None:
    session = get_session()

    # Verificar si hay datos en la base de datos
    existe = session.exec(select(Region)).first()
    # Si hay datos, se indica y no se hace nada
    if existe:
        print("La base de datos ya contiene datos.")
        session.close()
        return
    # Si no hay datos, se va a poblar la base de datos
    print("Poblando base de datos...")

    ### Agregar nuevos datos
    # Datos de regiones
    regiones = [
        Region(
            nombre="Kanto",
            generacion=1,
            descripcion="Primera región Pokémon"
        ),
        Region(
            nombre="Johto",
            generacion=2,
            descripcion="Región vecina de Kanto"
        ),
        Region(
            nombre="Hoenn",
            generacion=3,
            descripcion="Región tropical"
        ),
        Region(
            nombre="Sinnoh",
            generacion=4,
            descripcion="Región montañosa"
        ),
    ]
    # Agregar todas las regiones a la sesion
    session.add_all(regiones)


    # Datos de los tipos de pokemon
    tipos = [
        Tipo(nombre="Fuego", color_hex="#FF4422"),
        Tipo(nombre="Agua", color_hex="#3399FF"),
        Tipo(nombre="Planta", color_hex="#77CC55"),
        Tipo(nombre="Electrico", color_hex="#FFCC33"),
        Tipo(nombre="Volador", color_hex="#8899FF"),
        Tipo(nombre="Veneno", color_hex="#AA5599"),
        Tipo(nombre="Tierra", color_hex="#DDBB55"),
        Tipo(nombre="Dragon", color_hex="#7766EE"),
    ]
    # Agregar los tipos de pokemon a la sesion
    session.add_all(tipos)
   

    # Datos de entrenadores
    entrenadores = [
        Entrenador(
            nombre="Ash",
            edad=15,
            insignias=8,
            es_campeon=True,
            region_id=1,
        ),
        Entrenador(
            nombre="Misty",
            edad=16,
            insignias=7,
            es_campeon=False,
            region_id=1,
        ),
        Entrenador(
            nombre="Brock",
            edad=17,
            insignias=6,
            es_campeon=False,
            region_id=1,
        ),
        Entrenador(
            nombre="Lance",
            edad=25,
            insignias=8,
            es_campeon=True,
            region_id=2,
        ),
        Entrenador(
            nombre="Ethan",
            edad=14,
            insignias=5,
            es_campeon=False,
            region_id=2,
        ),
        Entrenador(
            nombre="May",
            edad=14,
            insignias=8,
            es_campeon=False,
            region_id=3,
        ),
        Entrenador(
            nombre="Steven",
            edad=24,
            insignias=8,
            es_campeon=True,
            region_id=3,
        ),
        Entrenador(
            nombre="Cynthia",
            edad=26,
            insignias=8,
            es_campeon=True,
            region_id=4,
        ),
    ]
    # Agregar los entrenadores a la sesion
    session.add_all(entrenadores)
    

    # Datos de pokemones
    pokemones = [
        Pokemon(nombre="Pikachu", nivel=85, puntos_vida=250, es_shiny=True, apodo="Chispa", entrenador_id=1),
        Pokemon(nombre="Charizard", nivel=90, puntos_vida=350, entrenador_id=1),
        Pokemon(nombre="Bulbasaur", nivel=18, puntos_vida=120, entrenador_id=1),

        Pokemon(nombre="Starmie", nivel=75, puntos_vida=280, entrenador_id=2),
        Pokemon(nombre="Psyduck", nivel=22, puntos_vida=140, entrenador_id=2),

        Pokemon(nombre="Onix", nivel=65, puntos_vida=300, entrenador_id=3),
        Pokemon(nombre="Geodude", nivel=15, puntos_vida=110, entrenador_id=3),

        Pokemon(nombre="Dragonite", nivel=95, puntos_vida=400, entrenador_id=4),
        Pokemon(nombre="Gyarados", nivel=88, puntos_vida=370, entrenador_id=4),
        Pokemon(nombre="Kingdra", nivel=82, puntos_vida=340, entrenador_id=4),

        Pokemon(nombre="Typhlosion", nivel=70, puntos_vida=290, entrenador_id=5),
        Pokemon(nombre="Noctowl", nivel=55, puntos_vida=220, entrenador_id=5),

        Pokemon(nombre="Blaziken", nivel=87, puntos_vida=330, entrenador_id=6),
        Pokemon(nombre="Swampert", nivel=80, puntos_vida=360, entrenador_id=6),

        Pokemon(nombre="Metagross", nivel=92, puntos_vida=410, es_shiny=True, entrenador_id=7),
        Pokemon(nombre="Aggron", nivel=78, puntos_vida=350, entrenador_id=7),

        Pokemon(nombre="Garchomp", nivel=94, puntos_vida=420, entrenador_id=8),
        Pokemon(nombre="Lucario", nivel=84, puntos_vida=310, es_shiny=True, apodo="Aura", entrenador_id=8),
        Pokemon(nombre="Roserade", nivel=68, puntos_vida=240, entrenador_id=8),
        Pokemon(nombre="Togekiss", nivel=72, puntos_vida=270, entrenador_id=8),
    ]
    # Agregar los pokemones a la sesion
    session.add_all(pokemones)


    # Agregar tipos a los pokemones mediante clave foranea
    pokemon_tipos = [
        # Pikachu
        PokemonTipo(pokemon_id=1, tipo_id=4),

        # Charizard
        PokemonTipo(pokemon_id=2, tipo_id=1),
        PokemonTipo(pokemon_id=2, tipo_id=5),

        # Bulbasaur
        PokemonTipo(pokemon_id=3, tipo_id=3),
        PokemonTipo(pokemon_id=3, tipo_id=6),

        # Starmie
        PokemonTipo(pokemon_id=4, tipo_id=2),

        # Psyduck
        PokemonTipo(pokemon_id=5, tipo_id=2),

        # Onix
        PokemonTipo(pokemon_id=6, tipo_id=7),

        # Geodude
        PokemonTipo(pokemon_id=7, tipo_id=7),

        # Dragonite
        PokemonTipo(pokemon_id=8, tipo_id=8),
        PokemonTipo(pokemon_id=8, tipo_id=5),

        # Gyarados
        PokemonTipo(pokemon_id=9, tipo_id=2),
        PokemonTipo(pokemon_id=9, tipo_id=5),

        # Kingdra
        PokemonTipo(pokemon_id=10, tipo_id=2),
        PokemonTipo(pokemon_id=10, tipo_id=8),

        # Typhlosion
        PokemonTipo(pokemon_id=11, tipo_id=1),

        # Noctowl
        PokemonTipo(pokemon_id=12, tipo_id=5),

        # Blaziken
        PokemonTipo(pokemon_id=13, tipo_id=1),

        # Swampert
        PokemonTipo(pokemon_id=14, tipo_id=2),
        PokemonTipo(pokemon_id=14, tipo_id=7),

        # Metagross
        PokemonTipo(pokemon_id=15, tipo_id=8),

        # Aggron
        PokemonTipo(pokemon_id=16, tipo_id=7),

        # Garchomp
        PokemonTipo(pokemon_id=17, tipo_id=8),
        PokemonTipo(pokemon_id=17, tipo_id=7),

        # Lucario
        PokemonTipo(pokemon_id=18, tipo_id=8),

        # Roserade
        PokemonTipo(pokemon_id=19, tipo_id=3),
        PokemonTipo(pokemon_id=19, tipo_id=6),

        # Togekiss
        PokemonTipo(pokemon_id=20, tipo_id=5),
    ]
    # Agregar los tipos a la sesion
    session.add_all(pokemon_tipos)


    # Datos de batallas y participaciones
    batallas = [
        Batalla(
            fecha="2026-01-10",
            lugar="Gimnasio de Ciudad Verde",
            rondas=3,
            ganador_id=1,
        ),
        Batalla(
            fecha="2026-01-15",
            lugar="Liga Johto",
            rondas=5,
            ganador_id=4,
        ),
        Batalla(
            fecha="2026-02-01",
            lugar="Torre Batalla",
            rondas=4,
            ganador_id=7,
        ),
        Batalla(
            fecha="2026-02-10",
            lugar="Liga Sinnoh",
            rondas=5,
            ganador_id=8,
        ),
        Batalla(
            fecha="2026-03-01",
            lugar="Frente Batalla",
            rondas=3,
            ganador_id=None,  # empate
        ),
        Batalla(
            fecha="2026-03-15",
            lugar="Estadio Pokémon",
            rondas=6,
            ganador_id=1,
        ),
    ]
    # Agregar las batallas a la sesion
    session.add_all(batallas)

    # Datos de participaciones en batallas
    participaciones = [
        # Batalla 1
        Participacion(
            entrenador_id=1,
            batalla_id=1,
            resultado="victoria"
        ),
        Participacion(
            entrenador_id=2,
            batalla_id=1,
            resultado="derrota"
        ),

        # Batalla 2
        Participacion(
            entrenador_id=4,
            batalla_id=2,
            resultado="victoria"
        ),
        Participacion(
            entrenador_id=5,
            batalla_id=2,
            resultado="derrota"
        ),

        # Batalla 3
        Participacion(
            entrenador_id=7,
            batalla_id=3,
            resultado="victoria"
        ),
        Participacion(
            entrenador_id=6,
            batalla_id=3,
            resultado="derrota"
        ),

        # Batalla 4
        Participacion(
            entrenador_id=8,
            batalla_id=4,
            resultado="victoria"
        ),
        Participacion(
            entrenador_id=4,
            batalla_id=4,
            resultado="derrota"
        ),

        # Batalla 5 (empate)
        Participacion(
            entrenador_id=2,
            batalla_id=5,
            resultado="empate"
        ),
        Participacion(
            entrenador_id=3,
            batalla_id=5,
            resultado="empate"
        ),

        # Batalla 6
        Participacion(
            entrenador_id=1,
            batalla_id=6,
            resultado="victoria"
        ),
        Participacion(
            entrenador_id=8,
            batalla_id=6,
            resultado="derrota"
        ),
    ]
    # Agregar las participaciones a la sesion
    session.add_all(participaciones)

    # Guardar los cambios en la base de datos
    session.commit()
    # Cerrar la sesion
    session.close()
    # Indicar proceso terminado
    print("Datos cargados correctamente.")




