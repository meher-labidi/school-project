# Installation

## Prerequisites

- Python 3.12
- PostgreSQL
- Docker (optional, for the container setup)
- Git

## Local setup

```bash
git clone <your-repo-url>
cd school_project
python -m venv env
env\Scripts\activate          # Mac/Linux: source env/bin/activate
pip install -r requirements.txt
```

## Environment file

Create a `.env` file in the project root (see `.env.example`):

```
SECRET_KEY=change-me
DEBUG=1
ALLOWED_HOSTS=localhost,127.0.0.1
POSTGRES_DB=schooldb
POSTGRES_USER=schooluser
POSTGRES_PASSWORD=schoolpass
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

## Database

Create the database in PostgreSQL:

```sql
CREATE DATABASE schooldb;
CREATE USER schooluser WITH PASSWORD 'schoolpass';
GRANT ALL PRIVILEGES ON DATABASE schooldb TO schooluser;
ALTER DATABASE schooldb OWNER TO schooluser;
```

## Run the project

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/login/

## Run with Docker

```bash
docker compose up --build
docker compose exec web python manage.py createsuperuser
docker compose exec web python manage.py test
```

The app is available at http://localhost:8000