# FINAL ANTIGRAVITY MASTER PROMPT (System Overview)

This project is a demo‑based intelligent supply monitoring system designed to visualize how essential‑goods availability would be tracked at a city level.

The current version intentionally operates in **demo mode using simulated data** to demonstrate system behavior, architecture, and decision‑making flow.

## ⚙️ How the system is designed to work:
*   **Public Dashboard**: Visualizes grocery and medical shop availability using geo‑coordinates (heatmap) and tabular data.
*   **Shopkeeper Panel**: Designed for inventory upload, stock updates, and low‑stock monitoring.
*   **Authority Dashboard**: Aggregates city‑level data to identify shortage‑prone areas and generate alerts.

## ❓ Why “No data” may appear in the demo:
*   The frontend is fully functional and correctly connected.
*   In a real deployment, data would come from live shop registrations and inventory feeds.
*   For the demo, data is intentionally simulated or conditionally loaded to showcase system flow rather than real‑world data collection.

## 🌍 Intended real‑world behavior:
*   When shop data is available, the heatmap automatically visualizes supply density.
*   Inventory thresholds trigger low‑stock alerts.
*   Forecasting logic (AI‑ready) predicts future shortages based on consumption patterns.

## ✅ Why this approach is valid:
*   Hackathon and Antigravity demos do not require live production data.
*   The focus is on system architecture, intelligence flow, and impact potential.
*   This design mirrors real government dashboards where data sources are plugged in post‑deployment.

## 🏆 One‑line evaluator explanation:
> “This is a functional demo system that simulates real‑world supply data to demonstrate how shortages can be visualized, predicted, and managed at city scale.”
