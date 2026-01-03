from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from airport_repo import (
    get_airports,
    get_airport_by_iata,
    get_routes_from,
    compare_airports,
    nearest_airport,
    airports_per_country,
    airports_per_continent,
    airports_per_region,
    most_connected_airports,
    direct_route,
    nearst_airport_by_iata
)

app = FastAPI(title="Airport Neo4j API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/airports")
def airports(limit: int = 50):
    return get_airports(limit)

@app.get("/airports/{iata}")
def airport(iata: str):
    return get_airport_by_iata(iata)

@app.get("/routes/{iata}")
def routes(iata: str, limit: int = 50):
    return get_routes_from(iata, limit)

@app.get("/compare")
def compare(iata1: str, iata2: str):
    return compare_airports(iata1, iata2)

@app.get("/nearest")
def nearest(lat: float, lon: float):
    return nearest_airport(lat, lon)

@app.get("/stats/airports-by-country")
def stats_country():
    return airports_per_country()

@app.get("/stats/airports-by-continent")
def stats_country():
    return airports_per_continent()

@app.get("/stats/airports-by-continent")
def stats_country():
    return airports_per_region()

@app.get("/stats/most-connected")
def stats_connected(limit: int = 10):
    return most_connected_airports(limit)

@app.get("/direct-route")
def direct(iata1: str, iata2: str):
    return direct_route(iata1, iata2)

@app.get("/search_aeroport")
def direct(iata1: str):
    return nearst_airport_by_iata(iata1)
