from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path
from src.api.routers.teams import router as teams_router
from src.api.routers.trends import router as trends_router  # si existant

app = FastAPI(title="NBA Analytics API", version="1.0.0")

# Mount static once at app level so templates can load CSS via /static/...
app.mount("/static", StaticFiles(directory="src/api/static"), name="static")

# Setup templates
# main.py is in src/api/, templates are in src/api/templates/
THIS_FILE = Path(__file__).resolve()
TEMPLATES_DIR = THIS_FILE.parent / "templates"
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

app.include_router(teams_router, prefix="/teams", tags=["Teams"])
app.include_router(trends_router, prefix="/trends", tags=["Trends"])


@app.get("/")
async def dashboard(request: Request):
    """Dashboard homepage with interactive API explorer."""
    return templates.TemplateResponse("dashboard.html", {"request": request})


@app.get("/api/info")
async def api_info():
    """API information endpoint (JSON)."""
    return JSONResponse({
        "message": "NBA Analytics API",
        "version": "1.0.0",
        "documentation": "/docs",
        "endpoints": {
            "teams": {
                "json": "/teams/season/{team_id}",
                "ui": "/teams/ui/{team_id}",
                "example": "/teams/season/1610612737"
            },
            "trends": {
                "json": "/trends/team/{team_id}?term=NBA",
                "ui": "/trends/ui/{team_id}?term=NBA",
                "example": "/trends/team/41?term=NBA"
            }
        },
        "interactive_docs": "/docs",
        "alternative_docs": "/redoc",
        "dashboard": "/"
    })
