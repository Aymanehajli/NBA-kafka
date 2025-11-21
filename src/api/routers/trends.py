from __future__ import annotations

from fastapi import APIRouter, Request, HTTPException, Query
from fastapi.templating import Jinja2Templates
from pathlib import Path
import pandas as pd
import numpy as np
from typing import List, Dict, Any
from datetime import datetime

router = APIRouter()

# Paths
THIS_FILE = Path(__file__).resolve()
API_DIR = THIS_FILE.parents[1]                  # .../src/api
TEMPLATES_DIR = API_DIR / "templates"           # .../src/api/templates
PROJECT_ROOT = THIS_FILE.parents[3]             # project root (where data/ is)
DATA_FILE = PROJECT_ROOT / "data" / "processed" / "analytics" / "team_monthly_trend.parquet"
CSV_FALLBACK = DATA_FILE.with_suffix(".csv")

templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

_DF_CACHE: pd.DataFrame | None = None


def _read_source() -> pd.DataFrame:
    if DATA_FILE.exists():
        try:
            return pd.read_parquet(DATA_FILE)
        except Exception:
            # Fall back to CSV if parquet engine is missing.
            if CSV_FALLBACK.exists():
                return pd.read_csv(CSV_FALLBACK)
            raise
    if CSV_FALLBACK.exists():
        return pd.read_csv(CSV_FALLBACK)
    raise FileNotFoundError(
        f"Trend analytics file not found. Expected one of: {DATA_FILE} or {CSV_FALLBACK}"
    )


def _load_df() -> pd.DataFrame:
    global _DF_CACHE
    if _DF_CACHE is None:
        df = _read_source()
        if "team_id" not in df.columns or "month" not in df.columns:
            raise FileNotFoundError("team_monthly_trend dataset is missing required columns.")

        df["month"] = pd.to_datetime(df["month"], errors="coerce")
        df["period"] = df["month"].dt.to_period("M").dt.strftime("%Y-%m")

        numeric_cols = ["games", "pts_total", "pts_avg"] + [c for c in df.columns if c.startswith("trend_")]
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")

        df = df.sort_values(["team_id", "month"])
        _DF_CACHE = df
    return _DF_CACHE


def _term_to_column(term: str, df: pd.DataFrame) -> str:
    cleaned = term.strip().lower().replace(" ", "_")
    candidates = [cleaned, f"trend_{cleaned}"]
    for candidate in candidates:
        if candidate in df.columns:
            return candidate
    raise HTTPException(status_code=404, detail=f"Trends column '{term}' not available in dataset")


def build_team_trend_series(team_id: int, term: str) -> List[Dict[str, Any]]:
    df = _load_df()
    team_df = df[df["team_id"] == team_id].copy()
    if team_df.empty:
        raise HTTPException(status_code=404, detail="Team not found or no games for this team")

    term_column = _term_to_column(term, df)
    series = team_df[["period", "games", "pts_avg", term_column]].copy()
    series = series.rename(columns={"pts_avg": "avg_pts", term_column: "trend_value"})

    series = series.replace([np.inf, -np.inf], np.nan)
    for col in ["avg_pts", "trend_value"]:
        if col in series.columns:
            series[col] = pd.to_numeric(series[col], errors="coerce").round(2)

    series = series.where(pd.notnull(series), None)
    return series.to_dict(orient="records")

# Routes
@router.get("/team/{team_id}")
def api_trend_team(team_id: int, term: str = Query("NBA")):
    return build_team_trend_series(team_id, term)

@router.get("/ui/{team_id}")
def show_trend_ui(request: Request, team_id: int, term: str = Query("NBA")):
    series = build_team_trend_series(team_id, term)
    # Clean NaN and formatting for template
    for row in series:
        for key, value in row.items():
            if value is None:
                row[key] = "-"
    return templates.TemplateResponse(
        "trend_stats.html",
        {"request": request, "series": series, "term": term, "team_id": team_id}
    )
