# Features

## Authentication API

| Endpoint | Method | Description |
|---|---|---|
| `/api/auth/register/` | POST | Create an account, returns a token |
| `/api/auth/login/` | POST | Returns a token |
| `/api/auth/logout/` | POST | Deletes the token |

Example (Mac/Linux):

```bash
curl -X POST localhost:8000/api/auth/register/ -H "Content-Type: application/json" \
  -d '{"username":"meher","email":"m@x.com","password":"StrongPass123!"}'
```

Example (Windows PowerShell):

```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:8000/api/auth/register/ -ContentType "application/json" -Body '{"username":"meher","email":"m@x.com","password":"StrongPass123!"}'
```

Send the token in the header `Authorization: Token <token>` on every API call.

## Roles and permissions

- `user` (default): can list and view schools. Any write returns **403 Forbidden**.
- `admin`: can create, update and delete schools and upload documents.
- The role cannot be chosen at registration. It is set by an administrator in the Django admin.

## Schools API

| Endpoint | Method | Who |
|---|---|---|
| `/api/schools/` | GET | any logged-in user |
| `/api/schools/` | POST | admin only |
| `/api/schools/<id>/` | GET | any logged-in user |
| `/api/schools/<id>/` | PUT/PATCH/DELETE | admin only |

## Schools web pages

- `/schools/`: list of schools
- `/schools/<id>/`: school detail and documents
- `/schools/add/`, `/schools/<id>/edit/`, `/schools/<id>/delete/`: admin only

## Document upload

`POST /api/schools/<id>/upload/` with a multipart form field named `file` (admin only).

## Tests

```bash
python manage.py test -v 2
```

10 tests cover registration, login, logout, permissions, CRUD and file upload.

## Screenshots

![PostgreSQL tables](images/postgres_tables.png)
### Permission test: normal user (403)

![403 for a normal user](images/api_403.png)

### Permission test: admin (success)

![Success for an admin](images/api_success.png)
### Register and login

![Register](images/api_register.png)

![Login](images/api_login.png)