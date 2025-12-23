import os
from neo4j import GraphDatabase
from dotenv import load_dotenv

# Charger les variables depuis .env
load_dotenv()

# Variables d'environnement Neo4j Aura
NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USER = os.getenv("NEO4J_USERNAME")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")
NEO4J_DATABASE = os.getenv("NEO4J_DATABASE", "neo4j")

# Vérification de sécurité
if not NEO4J_URI:
    raise ValueError("❌ NEO4J_URI manquant dans .env")

if not NEO4J_USER:
    raise ValueError("❌ NEO4J_USERNAME manquant dans .env")

if not NEO4J_PASSWORD:
    raise ValueError("❌ NEO4J_PASSWORD manquant dans .env")

# Création du driver Neo4j Aura (TLS via neo4j+s obligatoire)
driver = GraphDatabase.driver(
    NEO4J_URI,
    auth=(NEO4J_USER, NEO4J_PASSWORD)
)

def get_session():
    """
    Retourne une session Neo4j (Aura)
    """
    return driver.session(database=NEO4J_DATABASE)

def close_driver():
    """
    Ferme proprement la connexion Neo4j
    """
    driver.close()
