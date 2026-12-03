
import { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [counts, setCounts] = useState({
    Car: 0,
    Motorcycle: 0,
    Bus: 0,
    Truck: 0
  });

  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchDashboardData = async () => {
    try {
      const response = await fetch(
        "http://127.0.0.1:5000/api/vehicle-counts"
      );

      if (!response.ok) {
        throw new Error("API connection failed");
      }

      const data = await response.json();

      setCounts({
        Car: data.counts?.Car || 0,
        Motorcycle: data.counts?.Motorcycle || 0,
        Bus: data.counts?.Bus || 0,
        Truck: data.counts?.Truck || 0
      });

      setTotal(data.total_vehicles || 0);
      setError("");

    } catch (err) {
      setError("Backend connection failed. Please start Flask.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDashboardData();

    const interval = setInterval(fetchDashboardData, 2000);

    return () => clearInterval(interval);
  }, []);

  const stats = [
    { name: "Cars", type: "Car", icon: "🚗" },
    { name: "Motorcycles", type: "Motorcycle", icon: "🏍️" },
    { name: "Buses", type: "Bus", icon: "🚌" },
    { name: "Trucks", type: "Truck", icon: "🚚" }
  ];

  return (
    <div className="dashboard">

      <header className="header">
        <div>
          <h1>🚦 Vehicle Analytics</h1>
          <p>Real-Time Vehicle Detection and Monitoring System</p>
        </div>

        <div className="header-actions">
          <span className="live-status">
            <span className="live-dot"></span>
            LIVE MONITORING
          </span>

          <button onClick={fetchDashboardData}>
            ↻ Refresh Data
          </button>
        </div>
      </header>

      {error && <div className="error">{error}</div>}

      <section className="summary">

        <div className="total-card">
          <span className="card-label">TOTAL VEHICLES</span>
          <h2>{loading ? "..." : total}</h2>
          <p>Vehicles detected and recorded</p>
        </div>

        {stats.map((item) => (
          <div className="stat-card" key={item.type}>
            <span className="stat-icon">{item.icon}</span>
            <p>{item.name}</p>
            <h2>{loading ? "..." : counts[item.type]}</h2>
            <span className="stat-caption">Detected vehicles</span>
          </div>
        ))}

      </section>

      <section className="panel distribution-panel">

        <div className="section-heading">
          <div>
            <h2>Vehicle Distribution</h2>
            <p>Category-wise vehicle detection statistics</p>
          </div>
          <span className="total-badge">{total} Total</span>
        </div>

        <div className="distribution-list">

          {stats.map((item) => {
            const value = counts[item.type] || 0;

            const percentage = total
              ? Math.round((value / total) * 100)
              : 0;

            return (
              <div className="bar-item" key={item.type}>

                <div className="bar-label">
                  <span>{item.icon} {item.name}</span>
                  <strong>{value} <small>({percentage}%)</small></strong>
                </div>

                <div className="bar-bg">
                  <div
                    className="bar-fill"
                    style={{ width: `${percentage}%` }}
                  ></div>
                </div>

              </div>
            );
          })}

        </div>

      </section>

      <footer>
        <p>Vehicle Analytics Dashboard</p>
        <span>Real-Time Detection | Tracking | Analytics</span>
      </footer>

    </div>
  );
}

export default App;
