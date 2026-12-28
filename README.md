# NASA FIRMS Wildfire ETL & Orbital Control Intelligence

An end-to-end geospatial data engineering and wildfire monitoring system built on **NASA FIRMS** (Fire Information for Resource Management System) near-real-time satellite thermal anomaly telemetry (`VIIRS_SNPP_NRT`, `VIIRS_NOAA20_NRT`, `VIIRS_NOAA21_NRT`, and `MODIS_NRT`). The pipeline validates and stores records in **SQLite**, serves live telemetry and risk classifications through **Vercel Serverless Functions**, dispatches automated and manual **Discord** alerts, and visualizes global hotspots in an interactive **Leaflet + Chart.js** web dashboard.

## Project Structure

- `Nasa_WildFire.ipynb` — Python/Jupyter ETL pipeline for NASA FIRMS data ingestion, schema validation, SQLite persistence, and batch exports (JSON / CSV / XLSX).
- `wildfire_pipeline.db` — SQLite database storing validated wildfire detection records.
- `index.html` — Interactive Orbital Control Intelligence web dashboard featuring Esri satellite maps, Leaflet hotspot visualization, Chart.js analytics, filtering, and manual/automatic alert controls.
- `api/firms.js` — Vercel serverless endpoint that fetches multi-sensor NASA FIRMS CSV telemetry, parses and validates coordinates, classifies FRP risk tiers, caches responses, and returns structured JSON.
- `api/satellites.js` — Vercel serverless endpoint that streams live `VIIRS_NOAA20_NRT` CSV telemetry from NASA FIRMS.
- `api/alert.js` — Vercel serverless endpoint that sends validated manual and automatic wildfire alerts to Discord with origin verification, payload sanitization, and cooldown rate-limiting.

## Risk Tier Thresholds

Fire risk severity is classified in `api/firms.js` using **Fire Radiative Power (FRP)** measured in megawatts (MW):

- **Extreme:** `FRP >= 100 MW`
- **High:** `30 MW <= FRP < 100 MW`
- **Moderate:** `10 MW <= FRP < 30 MW`
- **Low:** `FRP < 10 MW`

## Deployment & Environment Variables (Vercel)

All sensitive credentials are stored server-side in **Vercel Environment Variables** and accessed via `process.env` inside `api/`:

- `FIRMS_MAP_KEY` — NASA FIRMS API map key used by `api/firms.js` and `api/satellites.js`.
- `DISCORD_WEBHOOK_URL` — Discord channel webhook URL used by `api/alert.js`. 

### API Endpoints

- `GET /api/firms?source=VIIRS_SNPP_NRT&days=1` — Returns validated JSON detections with FRP risk classifications.
- `GET /api/satellites` — Returns raw `VIIRS_NOAA20_NRT` CSV telemetry.
- `POST /api/alert` — Dispatches manual or automatic high/extreme-risk alerts to Discord.

## Run Locally

1. Clone the repository and open the folder.
2. Create a virtual environment: `python -m venv .venv`
3. Install the libraries: `.venv\Scripts\python -m pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and add your own keys.
5. Run the pipeline cell in `Nasa_WildFire.ipynb`, then the EDA cell.
6. Print the summary numbers: `.venv\Scripts\python eda_summary.py

## EDA Findings
Based on a random sample of 200 validated detections from NASA FIRMS (19 December 2026).

- **Brightness:** the average was 314.23 K and the median was 308.05 K. The highest was 367.00 K.
- **Risk tiers:** 5% Extreme, 20% High, 53% Moderate and 22% Low.
- **Location:** 100% of the detections were north of the equator.
- **Hottest detection:** latitude 67.54965, longitude 83.20170.
- **Limitation:** this is one day of data from one satellite, so it does not show long-term trends.

The notebook sets risk tiers by brightness: Extreme above 350 K, High above 325 K, Moderate above 300 K. The website uses Fire Radiative Power instead.
