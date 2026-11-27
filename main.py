
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent

# Static files
app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)

# HTML Templates
templates = Jinja2Templates(
    directory=BASE_DIR / "templates"
)


# Home Page
@app.get("/")
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"request": request}
    )


# Test API
@app.get("/api/health")
async def health():

    return {
        "status": "success",
        "message": "Portfolio Backend is Running!"
    }
