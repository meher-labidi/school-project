# School Management API

A Django web application and REST API to manage schools and their documents.

## What it does

- **Authentication**: sign up, login and logout through web pages and through a token-based API.
- **Roles**: two roles, `admin` and `user`. Admins can create, edit and delete schools. Normal users can only read.
- **Schools CRUD**: create, read, update and delete schools (name, address, student count) via the API and HTML pages.
- **Document uploads**: attach files to a school through an upload endpoint.
- **PostgreSQL**: all data is stored in a PostgreSQL database.
- **Docker**: the whole stack (web + database) starts with one command.

## Documentation

- [Installation](installation.md)
- [Features](features.md)
- [Requirements](requirements.md)