const BASE_URL = "http://localhost:8000";

export async function getAirports(limit = 50) {
  const res = await fetch(`${BASE_URL}/airports?limit=${limit}`);
  return res.json();
}

export async function getRoutesFrom(iata, limit = 100) {
  const res = await fetch(`${BASE_URL}/routes/${iata}?limit=${limit}`);
  return res.json();
}
