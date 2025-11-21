# NBA Analytics Dashboard

A comprehensive NBA analytics platform featuring team statistics, Google Trends integration, and an interactive web dashboard.

## 👥 Authors

- **Aymane Hajli**
- **Mourad Sidali**

## 📋 Project Overview

This project provides a complete analytics solution for NBA data, combining team performance metrics with Google Trends analysis. The platform includes:

- **Data Pipeline**: ETL processes for cleaning and processing NBA game data
- **Data Mart**: Star schema data warehouse with fact and dimension tables
- **RESTful API**: FastAPI-based API with JSON endpoints and HTML views
- **Interactive Dashboard**: Modern web dashboard with visualizations and KPIs
- **Google Trends Integration**: Monthly trend analysis for NBA-related terms

## 🏗️ Architecture

```
projet_NBA/
├── data/
│   ├── raw/                    # Raw data files (not in repo)
│   └── processed/
│       ├── analytics/          # Aggregated analytics data
│       ├── dims/               # Dimension tables
│       └── fact/               # Fact tables
├── src/
│   ├── api/                    # FastAPI application
│   │   ├── main.py            # Main FastAPI app
│   │   ├── routers/           # API route handlers
│   │   ├── static/            # CSS and static files
│   │   └── templates/         # HTML templates
│   ├── cleaning/              # ETL scripts
│   ├── datamart/              # Data mart builders
│   ├── ingestion/             # Data ingestion scripts
│   ├── insight/               # Analytics and insights
│   └── processing/            # Data processing scripts
├── notebooks/                 # Jupyter notebooks for exploration
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🚀 Features

### 1. Team Statistics API
- Season-by-season aggregated statistics
- Points, rebounds, assists per game
- Win rate calculations
- JSON API and HTML UI endpoints

### 2. Trends Analysis API
- Google Trends integration
- Monthly trend analysis
- Multiple trend terms (NBA, LeBron James, Golden State Warriors, NBA Finals)
- Time series visualization

### 3. Interactive Dashboard
- **Real-time KPIs**: Points/Game, Rebounds/Game, Assists/Game, Win Rate
- **Interactive Charts**: 
  - Line charts for performance trends
  - Bar charts for win rates
  - Comparison charts for trends vs performance
- **Data Tables**: Detailed statistics in sortable tables
- **CSV Export**: Download data as CSV files
- **Auto-refresh**: Configurable automatic data refresh

### 4. Data Pipeline
- Data cleaning and normalization
- Star schema data warehouse design
- Fact and dimension table generation
- Aggregated analytics datasets

## 🛠️ Installation

### Prerequisites

- Python 3.9+
- pip
- Git

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone git@github.com:Aymanehajli/NBA-kafka.git
   cd NBA-kafka
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Prepare data files**
   - Place raw NBA data files in `data/raw/`
   - Run ETL processes to generate processed data:
     ```bash
     python src/cleaning/etl_nba.py
     python src/processing/centralize_nba.py
     python src/datamart/build_aggregates.py
     ```

5. **Run the API server**
   ```bash
   uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
   ```

6. **Access the dashboard**
   - Open your browser and navigate to: `http://localhost:8000/`
   - API documentation: `http://localhost:8000/docs`

## 📡 API Endpoints

### Teams API

- **GET** `/teams/season/{team_id}` - Get season statistics for a team (JSON)
- **GET** `/teams/ui/{team_id}` - Get team statistics UI page

### Trends API

- **GET** `/trends/team/{team_id}?term={term}` - Get trend analysis for a team (JSON)
- **GET** `/trends/ui/{team_id}?term={term}` - Get trend analysis UI page

### General

- **GET** `/` - Dashboard homepage
- **GET** `/api/info` - API information (JSON)
- **GET** `/docs` - Interactive API documentation (Swagger UI)
- **GET** `/redoc` - Alternative API documentation (ReDoc)

## 📊 Data Structure

### Dimension Tables
- `dim_team.csv` - Team information
- `dim_date.csv` - Date dimension
- `dim_season.csv` - Season information
- `dim_trends_topic.csv` - Google Trends topics

### Fact Tables
- `fact_game_stats.csv` - Game-level statistics with trends

### Analytics Tables
- `team_season_performance.parquet` - Season-level team aggregations
- `team_monthly_trend.parquet` - Monthly trend analysis

## 🎯 Usage Examples

### Using the Dashboard

1. **View Team Statistics**
   - Select a team ID (e.g., 1610612737)
   - Click "Load Statistics"
   - View KPIs, charts, and detailed tables

2. **Analyze Trends**
   - Select a team ID (e.g., 41)
   - Choose a trend term (NBA, LeBron James, etc.)
   - Click "Load Trends"
   - View trend charts and comparisons

3. **Export Data**
   - Click "Download as CSV" below any table
   - Data is exported in CSV format

### Using the API

```bash
# Get team statistics
curl http://localhost:8000/teams/season/1610612737

# Get trend analysis
curl "http://localhost:8000/trends/team/41?term=NBA"
```

## 🔧 Configuration

### Environment Variables

No environment variables are currently required. All configuration is file-based.

### Data Sources

- NBA game data (CSV files)
- Google Trends data (CSV files)

## 📦 Dependencies

Key dependencies include:
- **FastAPI** - Modern web framework
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Chart.js** - Interactive charts (via CDN)
- **Jinja2** - Template engine

See `requirements.txt` for the complete list.

## 🤝 Contributing

This is a collaborative project between Aymane Hajli and Mourad Sidali.

## 📝 License

This project is created for educational purposes as part of the M2 program.

## 🐛 Troubleshooting

### Common Issues

1. **Port already in use**
   - Change the port in the uvicorn command
   - Or stop the process using port 8000

2. **Data files not found**
   - Ensure data files are in the correct directories
   - Run ETL scripts to generate processed data

3. **Import errors**
   - Verify virtual environment is activated
   - Reinstall dependencies: `pip install -r requirements.txt`

## 📞 Support

For issues or questions, please contact:
- Aymane Hajli
- Mourad Sidali

## 🔄 Version History

- **v1.0.0** - Initial release with dashboard, API, and data pipeline

---

**Note**: This project is part of the M2 Data Engineering program and demonstrates best practices in data pipeline development, API design, and interactive dashboard creation.

