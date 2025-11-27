# Python Gradient Generator

![Python](https://img.shields.io/badge/python-3.12.7-blue)
![FastAPI](https://img.shields.io/badge/fastapi-latest-brightgreen)
![HTMX](https://img.shields.io/badge/htmx-latest-orange)
![Tailwind](https://img.shields.io/badge/tailwindcss-latest-blue)
![Jinja2](https://img.shields.io/badge/jinja2-latest-yellow)
![Render](https://img.shields.io/badge/render-deployed-brightgreen)

**Full random gradient generator with instant updates**

> Generates beautiful random gradients asynchronously without reloading the page.  
> Provides copy buttons for individual colors and full CSS gradients.

---

## Endpoints

| Path             | Method | Description                                                        |
|------------------|--------|--------------------------------------------------------------------|
| `/`              | `GET`  | Main page with initial gradient container and generate button      |
| `/gradient`      | `GET`  | Returns a new gradient partial (HTMX) with two random hex colors   |

---

## Features

- **Random gradient preview** with two colors generated on the server  
- **Copy individual colors** or full **CSS gradient** with one click  
- Instant updates using **HTMX** without full page reload  
- Smooth animations and responsive UI via **Tailwind CSS**  
- Built with **FastAPI** backend and **Jinja2** templates  
- Fully asynchronous updates  

---

## Technology Stack

- **Python 3.12**  
- **FastAPI** – lightweight high-performance web framework  
- **Jinja2** – template engine for dynamic HTML  
- **HTMX** – partial updates and dynamic content loading  
- **Tailwind CSS** – utility-first responsive UI  
- **Render.com** – zero-config deployment
