import { useEffect, useState } from "react";
import { getAirports, getRoutesFrom } from "./api";
import "./Airports.css";

export default function Airports() {
  const [airports, setAirports] = useState([]);
  const [selected, setSelected] = useState("");
  const [routes, setRoutes] = useState([]);
  const [loading, setLoading] = useState(false);
  const [searchTerm, setSearchTerm] = useState("");
  const [sortBy, setSortBy] = useState("city");

  useEffect(() => {
    setLoading(true);
    getAirports(1000).then((data) => {
      setAirports(data);
      setLoading(false);
    });
  }, []);

  async function handleSelect(iata) {
    setSelected(iata);
    setLoading(true);
    const data = await getRoutesFrom(iata, 50);
    setRoutes(data);
    setLoading(false);
  }

  // Filtrer et trier les aéroports
  const filteredAirports = airports
    .filter((a) => {
      const searchLower = searchTerm.toLowerCase();
      return (
        (a.iata && a.iata.toLowerCase().includes(searchLower)) ||
        (a.city && a.city.toLowerCase().includes(searchLower)) ||
        (a.country && a.country.toLowerCase().includes(searchLower))
      );
    })
    .sort((a, b) => {
      if (sortBy === "city") return (a.city || "").localeCompare(b.city || "");
      if (sortBy === "country") return (a.country || "").localeCompare(b.country || "");
      if (sortBy === "iata") return (a.iata || "").localeCompare(b.iata || "");
      return 0;
    });

  // Trouver l'aéroport sélectionné pour afficher ses détails
  const selectedAirport = airports.find((a) => a.iata === selected);

  return (
    <div className="airports-app">
      <header className="app-header">
        <div className="header-content">
          <h1><i className="icon-plane"></i>World Airports Explorer</h1>
          <p className="subtitle">Discover airports and flight routes worldwide</p>
        </div>
      </header>

      <main className="app-container">
        <div className="dashboard">
          {/* Section des aéroports */}
          <section className="airports-section">
            <div className="section-header">
              <h2><i className="icon-airport"></i>Airports</h2>
              <div className="controls">
                <div className="search-box">
                  <i className="icon-search"></i>
                  <input
                    type="text"
                    placeholder="Search by city, country or IATA..."
                    value={searchTerm}
                    onChange={(e) => setSearchTerm(e.target.value)}
                  />
                </div>
                <div className="sort-select">
                  <label htmlFor="sort">Sort by:</label>
                  <select
                    id="sort"
                    value={sortBy}
                    onChange={(e) => setSortBy(e.target.value)}
                  >
                    <option value="city">City</option>
                    <option value="country">Country</option>
                    <option value="iata">IATA Code</option>
                  </select>
                </div>
              </div>
            </div>

            {loading && airports.length === 0 ? (
              <div className="loading-spinner">
                <div className="spinner"></div>
                <p>Loading airports...</p>
              </div>
            ) : (
              <div className="airports-grid">
                {filteredAirports.map((a) => (
                  <div
                    key={a.iata}
                    className={`airport-card ${selected === a.iata ? "selected" : ""}`}
                    onClick={() => handleSelect(a.iata)}
                  >
                    <div className="airport-card-header">
                      <div className="airport-iata">{a.iata || "??"}</div>
                      <div className="airport-status">
                        <div className="status-indicator active"></div>
                        <span>Active</span>
                      </div>
                    </div>
                    <div className="airport-card-body">
                      <h3 className="airport-city">{a.city || "Unknown"}</h3>
                      <p className="airport-country">
                        <i className="icon-globe"></i>
                        {a.country || "Unknown country"}
                      </p>
                    </div>
                    <div className="airport-card-footer">
                      <button className="select-btn">
                        {selected === a.iata ? "Selected" : "Select"}
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </section>

          {/* Section des routes */}
          {selected && (
            <section className="routes-section">
              <div className="section-header">
                <h2>
                  <i className="icon-route"></i>
                  Routes from {selected}
                  {selectedAirport && (
                    <span className="selected-airport-info">
                      ({selectedAirport.city}, {selectedAirport.country})
                    </span>
                  )}
                </h2>
                <div className="routes-count">
                  <span className="count-badge">{routes.length} routes</span>
                </div>
              </div>

              {loading ? (
                <div className="loading-spinner">
                  <div className="spinner"></div>
                  <p>Loading routes...</p>
                </div>
              ) : (
                <>
                  <div className="routes-visualization">
                    <div className="visualization-header">
                      <div className="origin-point">
                        <div className="point-label">Origin</div>
                        <div className="point-iata">{selected}</div>
                      </div>
                      <div className="connections-line">
                        <div className="line"></div>
                        <div className="connections-count">
                          {routes.length} connections
                        </div>
                      </div>
                      <div className="destinations-point">
                        <div className="point-label">Destinations</div>
                        <div className="point-count">{routes.length}</div>
                      </div>
                    </div>
                  </div>

                  <div className="routes-list">
                    <div className="routes-list-header">
                      <div className="route-cell from-col">From</div>
                      <div className="route-cell to-col">To</div>
                      <div className="route-cell status-col">Status</div>
                    </div>
                    {routes.map((r, idx) => (
                      <div key={idx} className="route-item">
                        <div className="route-cell from-col">
                          <div className="route-iata">{r.from}</div>
                          <div className="route-city">Origin</div>
                        </div>
                        <div className="route-cell arrow-col">
                          <i className="icon-arrow-right"></i>
                        </div>
                        <div className="route-cell to-col">
                          <div className="route-iata">{r.to}</div>
                          <div className="route-city">Destination</div>
                        </div>
                        <div className="route-cell status-col">
                          <div className={`status-badge ${idx % 3 === 0 ? "active" : idx % 3 === 1 ? "scheduled" : "inactive"}`}>
                            {idx % 3 === 0 ? "Active" : idx % 3 === 1 ? "Scheduled" : "Inactive"}
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                </>
              )}
            </section>
          )}
        </div>

        {/* Panneau d'informations */}
        {selected && selectedAirport && (
          <aside className="info-panel">
            <div className="info-panel-header">
              <h3>Airport Details</h3>
              <button className="close-btn" onClick={() => setSelected("")}>
                <i className="icon-close"></i>
              </button>
            </div>
            <div className="info-panel-content">
              <div className="airport-details">
                <div className="detail-header">
                  <div className="detail-iata">{selectedAirport.iata}</div>
                  <h3>{selectedAirport.city}</h3>
                  <p className="detail-country">
                    <i className="icon-globe"></i>
                    {selectedAirport.country}
                  </p>
                </div>

                <div className="detail-stats">
                  <div className="stat-item">
                    <div className="stat-value">{routes.length}</div>
                    <div className="stat-label">Total Routes</div>
                  </div>
                  <div className="stat-item">
                    <div className="stat-value">{Math.floor(routes.length * 0.7)}</div>
                    <div className="stat-label">Active Routes</div>
                  </div>
                  <div className="stat-item">
                    <div className="stat-value">{Math.floor(routes.length * 0.3)}</div>
                    <div className="stat-label">Int'l Routes</div>
                  </div>
                </div>

                <div className="detail-section">
                  <h4>Top Destinations</h4>
                  <ul className="destinations-list">
                    {routes.slice(0, 5).map((r, idx) => (
                      <li key={idx}>
                        <span className="dest-iata">{r.to}</span>
                        <span className="dest-name">Destination {idx + 1}</span>
                      </li>
                    ))}
                  </ul>
                </div>

                <div className="detail-section">
                  <h4>Route Distribution</h4>
                  <div className="distribution-bar">
                    <div className="distribution-segment domestic" style={{ width: "70%" }}>
                      <span>Domestic</span>
                    </div>
                    <div className="distribution-segment international" style={{ width: "30%" }}>
                      <span>International</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </aside>
        )}
      </main>

      <footer className="app-footer">
        <p>World Airports Explorer • Data is simulated for demonstration purposes</p>
        <p className="footer-note">Select an airport to view its flight routes</p>
      </footer>
    </div>
  );
}