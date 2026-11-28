# Flask Login Page

A minimal Flask application that renders a login page.

**Live demo:** <https://flask-app-login.vercel.app>

## Current scope

`app.py` exposes a single `/login` route that renders `templates/login.html`. It is a UI prototype: no credentials are processed, validated, or stored.

## Tech stack

- Python
- Flask
- Jinja2
- HTML/CSS

## Run locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install flask
python app.py
```

Then open <http://127.0.0.1:5000/login>.

## Project structure

```
app.py              Flask app and routes
templates/          Jinja2 templates
static/             Styles and assets
vercel.json         Deployment configuration
```

## Notes

- No authentication backend, database, session handling, or CSRF protection.
- `debug=True` is enabled; disable it before deploying anywhere real.
- The live deployment may be unavailable or return an error.
