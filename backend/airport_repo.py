from neo4j_db import get_session

#  voir fichierrrrr main poursavoir les repertoirrrrr a utiliserrrrrr


# --------------------------------------------------
# Consultation des informations sur les aéroports
#    (Requête Filtre)
# --------------------------------------------------
def get_airports(limit=50):
    query = """
    MATCH (a:Airport)
    RETURN
      a.iata AS iata,
      a.icao AS icao,
      a.descr AS name,
      a.city AS city,
      a.country AS country,
      a.continent AS continent,
      a.lat AS lat,
      a.lon AS lon
    LIMIT $limit
    """
    with get_session() as session:
        return [r.data() for r in session.run(query, limit=limit)]


# --------------------------------------------------
# Chercher un aéroport spécifique (IATA)
#    (Requête Filtre)
# --------------------------------------------------
def get_airport_by_iata(iata):
    query = """
    MATCH (a:Airport {iata:$iata})
    RETURN
      a.iata AS iata,
      a.icao AS icao,
      a.descr AS name,
      a.city AS city,
      a.country AS country,
      a.continent AS continent,
      a.lat AS lat,
      a.lon AS lon
    """
    with get_session() as session:
        result = session.run(query, iata=iata)
        return result.single()


# --------------------------------------------------
# Visualisation des routes aériennes
#    (Requête Chemin)
# --------------------------------------------------
def get_routes_from(iata, limit=50):
    query = """
    MATCH (a:Airport {iata:$iata})-[:ROUTE]->(b:Airport)
    RETURN a.iata AS from, b.iata AS to
    LIMIT $limit
    """
    with get_session() as session:
        return [r.data() for r in session.run(query, iata=iata, limit=limit)]


# --------------------------------------------------
# 4. Comparaison entre deux aéroports
#    (Requête Filtre)
# --------------------------------------------------
def compare_airports(iata1, iata2):
    query = """
    MATCH (a:Airport)
    WHERE a.iata IN [$iata1, $iata2]
    RETURN
      a.iata AS iata,
      a.city AS city,
      a.country AS country,
      a.runways AS runways,
      a.longest AS longest_runway,
      a.altitude AS altitude
    """
    with get_session() as session:
        return [r.data() for r in session.run(query, iata1=iata1, iata2=iata2)]


# --------------------------------------------------
# 5. Trouver l’aéroport le plus proche
#    (Requête Chemin / Distance)
# --------------------------------------------------
def nearest_airport(lat, lon):
    query = """
    MATCH (a:Airport)
    WITH a,
         point({
           latitude: toFloat(a.lat),
           longitude: toFloat(a.lon)
         }) AS p1,
         point({
           latitude: toFloat($lat),
           longitude: toFloat($lon)
         }) AS p2
    RETURN
      a.iata AS iata,
      a.city AS city,
      point.distance(p1, p2) AS distance
    ORDER BY distance ASC
    LIMIT 1
    """
    with get_session() as session:
        result = session.run(query, lat=lat, lon=lon)
        return result.single()

# --------------------------------------------------
# Trouver les aeroports entrer iata sortiii iata lat lon ////newwww
# --------------------------------------------------
def nearst_airport_by_iata(iata):
    query = """
    MATCH (a:Airport {iata:$iata})
    RETURN
      a.iata AS iata,
      a.lat AS lat,
      a.lon AS lon
    """
    with get_session() as session:
        result = session.run(query, iata=iata)
        return result.single()
    

# --------------------------------------------------
# Trouver tout les aeroport 
# --------------------------------------------------
def nearst_airport_by_iata(iata):
    query = """
    MATCH (a:Airport {iata:$iata})
    RETURN
      a.iata AS iata,
      a.lat AS lat,
      a.lon AS lon
    """
    with get_session() as session:
        result = session.run(query, iata=iata)
        return result.single()



# --------------------------------------------------
# Nombre d’aéroports par pays
#    (Requête Agrégation)
# --------------------------------------------------
def airports_per_country():
    query = """
    MATCH (a:Airport)
    RETURN
      a.country AS country,
      count(a) AS airport_count
    ORDER BY airport_count DESC
    """
    with get_session() as session:
        return [r.data() for r in session.run(query)]

# --------------------------------------------------
#    Nombre d’aéroports par continent
#    (Requête Agrégation)
# --------------------------------------------------
def airports_per_continent():
    query = """
    MATCH (a:Airport)
    RETURN
      a.continent AS continent,
      count(a) AS airport_count
    ORDER BY airport_count DESC
    """
    with get_session() as session:
        return [r.data() for r in session.run(query)]
    # --------------------------------------------------
#   Nombre d’aéroports par region
#    (Requête Agrégation)
# --------------------------------------------------
def airports_per_region():
    query = """
    MATCH (a:Airport)
    RETURN
      a.region AS continent,
      count(a) AS airport_count
    ORDER BY airport_count DESC
    """
    with get_session() as session:
        return [r.data() for r in session.run(query)]
# --------------------------------------------------
# Aéroports les mieux connectés
#    (Requête Analyse)
# --------------------------------------------------
def most_connected_airports(limit=10):
    query = """
    MATCH (a:Airport)-[:ROUTE]->()
    RETURN
      a.iata AS iata,
      count(*) AS connections
    ORDER BY connections DESC
    LIMIT $limit
    """
    with get_session() as session:
        return [r.data() for r in session.run(query, limit=limit)]


# --------------------------------------------------
# Destinations directes entre deux aéroports
#    (Requête Voisin)
# --------------------------------------------------
def direct_route(iata1, iata2):
    query = """
    MATCH (a:Airport {iata:$iata1})-[:ROUTE]->(b:Airport {iata:$iata2})
    RETURN a.iata AS from, b.iata AS to
    """
    with get_session() as session:
        return session.run(query, iata1=iata1, iata2=iata2).single()
