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

Python 3.11 or newer is required.

Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Keep the name `venv`: the frontend's `npm run start-api` looks for it.

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run locally

```bash
flask --app main run --debug
```

The API is normally available at `http://127.0.0.1:5000`.

## Text messages

`sms.py` reads the Twilio account from two environment variables:

```bash
export TWILIO_ACCOUNT_SID=...
export TWILIO_AUTH_TOKEN=...
```

No API route sends texts yet. To run the tests, which never contact Twilio:

```bash
python -m unittest
```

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
sms.py        Sends text messages through Twilio
test_sms.py   Tests for sms.py
requirements.txt
mobilefoodalerts.db
```

## Known limitations

- This is a hackathon-era prototype
- Database tables are recreated on every startup
- Event and provider information may be outdated
- Sample phone numbers and schedules are for development only
- API routes and response formats are incomplete

## License

MIT License.
