from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import secrets

# Initialize FastAPI app
app = FastAPI()

# Jinja2 templates directory
templates = Jinja2Templates(directory="templates")


def random_hex() -> str:
    """
    Generate a secure random 6-digit HEX color string, e.g. #a1b2c3.
    Uses `secrets` for cryptographically-strong randomness (no external API).
    """
    return "#" + secrets.token_hex(3)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """
    Render the main page. The page loads a server-rendered initial gradient
    by requesting the HTMX partial on page load.
    """
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/gradient", response_class=HTMLResponse)
async def gradient_partial(request: Request):
    """
    Return an HTMX partial containing the gradient card and color controls.
    Generates two random hex colors and a CSS linear-gradient string.
    """
    c1 = random_hex()
    c2 = random_hex()
    css = f"linear-gradient(135deg, {c1}, {c2})"
    return templates.TemplateResponse("gradient_partial.html", {
        "request": request,
        "c1": c1,
        "c2": c2,
        "css": css,
    })
