# Mobile Market Alerts Backend

A Flask API prototype for a Hack the Gap project that helps people discover nearby farmers markets, free meals, food shelves, and mobile food services.

The repository includes a SQLite database and sample users, providers, service types, and event schedules.

## Tech stack

- Python
- Flask
- Flask-SQLAlchemy
- Flask-CORS
- SQLite
- Twilio integration placeholder

## Setup

Python 3.8 or newer is recommended.

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run locally

```bash
export FLASK_APP=main.py
export FLASK_ENV=development
flask run
```

The API is normally available at `http://127.0.0.1:5000`.

## Database behavior

On startup, `main.py` clears and recreates the SQLite database from `data.py`.

The data includes:

- Three example users
- Farmers markets
- Free meal providers
- Food shelves
- Example service events

Avoid running this application against data that must be preserved; startup currently drops existing tables.

## API

The project currently exposes:

```text
GET  /api
POST /api
```

Additional route documentation should be added as the API is finalized.

## Project structure

```text
main.py       Flask application and database models
data.py       Sample users, providers, service types, and events
twilio.py     Twilio-related code
requirements.txt
mobilefoodalerts.db
```

## Known limitations

- This is a hackathon-era prototype
- Dependencies include obsolete platform-specific packages
- Database tables are recreated on every startup
- Event and provider information may be outdated
- Sample phone numbers and schedules are for development only
- API routes and response formats are incomplete
- The current dependency list includes machine-specific Conda and Windows packages

Dependency cleanup and environment isolation are recommended before production use.

## License

MIT License.
