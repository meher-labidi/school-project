# School Management – Django Technical Test

Django + Django REST Framework application with:

- User authentication (sign up, login, logout) and roles (admin / regular user)
- REST API for register / login / logout (token authentication)
- Schools CRUD (web pages and REST API), restricted to admins for write actions
- File upload linked to schools
- PostgreSQL database
- Unit tests
- Docker / docker-compose
- MkDocs documentation

## Prerequisites

- Docker and Docker Compose

## Quick start (Docker)

The `.env` file is included with development values, so no extra setup is needed.

```bash
docker compose up --build
```

> The logs show `Listening at http://0.0.0.0:8000`. This is only the address
> the server binds to inside the container.
> **Open the application in your browser at http://localhost:8000 or  http://127.0.0.1:8000/** 

Create an admin account (in a second terminal):

```bash
docker compose exec web python manage.py createsuperuser
```

To give the admin role to a regular user, edit the user in the Django admin
and set the `Role` field to `Admin`.

## URLs

| URL | Description |
|---|---|
| http://localhost:8000/login/ | Login page |
| http://localhost:8000/signup/ | Sign up page |
| http://localhost:8000/schools/ | Schools list (web) |
| http://localhost:8000/admin/ | Django admin |
| http://localhost:8000/api/schools/ | Schools API |
| http://localhost:8000/api/schools/{id}/upload/ | Upload a file for a school (admin only) |
| http://localhost:8000/api/auth/register/ | API: register |
| http://localhost:8000/api/auth/login/ | API: login (returns a token) |
| http://localhost:8000/api/auth/logout/ | API: logout (requires token) |

API requests (except register and login) need the header
`Authorization: Token <your_token>`.

## Run the tests

```bash
docker compose exec web python manage.py test -v 2
```

The results of the last run are in `test_results.txt`.

## Documentation (MkDocs)

The documentation is in the `docs/` folder and the generated site is in `site/`
(open `site/index.html` directly in a browser, or serve it with MkDocs).

Port 8000 is already used by the application, so serve the docs on another port:

```bash
pip install mkdocs
mkdocs serve -a 127.0.0.1:8001
```

Then open http://127.0.0.1:8001

## Local setup (without Docker)

1. Create a PostgreSQL database matching the values in `.env`
   (`POSTGRES_HOST` must be `localhost` instead of `db`).
2. Then:

```bash
python -m venv env
source env/bin/activate        # Windows: env\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

More details are in `docs/installation.md`.

## Project structure

```
accounts/   custom User model (roles), auth API, sign up page
schools/    School and SchoolDocument models, API, web views, tests
config/     Django settings and root URLs
templates/  HTML templates
docs/       MkDocs documentation
```
