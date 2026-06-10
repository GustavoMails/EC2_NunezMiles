# Proyecto SQLModel - Pokédex Pokemon

## Descripción

Este proyecto consiste en el diseño e implementación de una base de datos relacional utilizando SQLModel y SQLite para gestionar información relacionada con entrenadores Pokémon, sus Pokémon, tipos, regiones y batallas.

El objetivo es aplicar conceptos de modelado relacional, relaciones entre entidades, consultas avanzadas mediante ORM y ejecución de consultas SQL crudas.

---

## Tecnologías Utilizadas

* Python 3.x
* SQLModel
* SQLite
* SQLAlchemy

---

## Estructura del Proyecto

```text
.
├── database.py
├── models.py
├── seed.py
├── queries.py
├── main.py
├── pokedex.db
├── requirements.txt
└── README.md
```

### Descripción de archivos

| Archivo     | Descripción                                           |
| ----------- | ----------------------------------------------------- |
| models.py   | Define las entidades y relaciones de la base de datos |
| database.py | Configuración del motor SQLite y sesiones             |
| seed.py     | Inserción de datos iniciales                          |
| queries.py  | Implementación de las consultas solicitadas           |
| main.py     | Punto de entrada del proyecto                         |
| pokedex.db  | Base de datos SQLite generada automáticamente         |

---

## Modelo de Datos

### Entidades Principales

#### Región

Representa una región del mundo Pokémon.

Atributos:

* id
* nombre
* generacion
* descripcion

#### Entrenador

Representa a un entrenador Pokemon.

Atributos:

* id
* nombre
* edad
* insignias
* es_campeon
* region_id

#### Pokémon

Representa un Pokémon perteneciente a un entrenador.

Atributos:

* id
* nombre
* nivel
* puntos_vida
* es_shiny
* apodo
* entrenador_id

#### Tipo

Representa los tipos elementales de los Pokémon.

Atributos:

* id
* nombre
* color_hex

#### Batalla

Representa una batalla entre entrenadores.

Atributos:

* id
* fecha
* lugar
* rondas
* ganador_id

---

## Relaciones

### Uno a Muchos (1:N)

* Región → Entrenadores
* Entrenador → Pokémon

### Muchos a Muchos (N:M)

* Pokémon ↔ Tipo (mediante PokemonTipo)
* Entrenador ↔ Batalla (mediante Participacion)

---

## Datos Iniciales

La base de datos se inicializa con:

* 4 regiones
* 8 tipos
* 8 entrenadores
* 20 Pokémon
* 6 batallas

Además se incluyen:

* Pokémon shiny
* Pokémon con apodo
* Pokémon con múltiples tipos
* Entrenadores campeones
* Batallas con empate

---

## Ejecución

### Instalar dependencias

```bash
pip install -r requirements.txt
```

### Ejecutar el proyecto

```bash
python main.py
```

La primera ejecución creará automáticamente la base de datos SQLite y cargará los datos iniciales.

---

## Consultas Implementadas

### Consulta 1

Pokémon de alto nivel.

Retorna los Pokémon cuyo nivel es mayor o igual a un umbral especificado.

### Consulta 2

Entrenadores campeones por región.

Obtiene todos los entrenadores campeones pertenecientes a una región dada.

### Consulta 3

Pokémon shiny con apodo.

Muestra Pokémon shiny que poseen un apodo junto con la información de su entrenador.

### Consulta 4

Promedio de nivel por entrenador.

Calcula el promedio de nivel de los Pokémon pertenecientes a cada entrenador.

### Consulta 5

Cantidad de Pokémon por tipo.

Cuenta cuántos Pokémon pertenecen a cada tipo.

### Consulta 6

Estadísticas de batallas.

Obtiene para cada entrenador:

* Batallas disputadas
* Victorias
* Derrotas

### Consulta 7

Región con mayor promedio de insignias.

Determina qué región posee el promedio más alto de insignias entre sus entrenadores.

### Consulta 8

Pokémon de mayor nivel por entrenador.

Consulta implementada mediante SQL crudo utilizando una subconsulta correlacionada para obtener el Pokémon de mayor nivel perteneciente a cada entrenador.

---

## Justificación de la Consulta SQL Cruda

La consulta libre utiliza una subconsulta correlacionada para identificar el Pokémon de mayor nivel asociado a cada entrenador.

Este tipo de consulta resulta más expresivo y legible en SQL puro que mediante la API ORM de SQLModel, permitiendo representar claramente la lógica relacional requerida.

---

## Autores

* Gustavo Miles
* Jorge Nuñez

