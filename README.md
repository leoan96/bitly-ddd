> **Note:** This project is a practice codebase built to explore and test
> **Domain-Driven Design (DDD)** and the **Hexagonal Architecture** (Ports & Adapters)
> pattern in Python. It is a Bitly-style URL shortener used purely as a learning exercise
> and is not intended for production use.

# Getting Started

This section walks through the complete first-time setup for this project.

## Prerequisites

Ensure the following tools are installed before continuing:

- **Python 3.14+**
- **Poetry** — Python dependency and virtual environment manager
- **Docker + Docker Compose** — used to run PostgreSQL locally

## Clone the Repository

```bash
git clone <repository-url>
cd bitly
```

## Configure Environment Variables

Copy `.env.example` to `.env` (or create `.env` manually) and fill in the required values:

```bash
cp .env.example .env
```

Required variables:

```env
# PostgreSQL connection strings
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/bitly
ALEMBIC_MIGRATION_DATABASE_URL=postgresql+psycopg2://user:password@localhost:5432/bitly

# DynamoDB access
AWS_ACCESS_KEY_ID=your-access-key-id
AWS_SECRET_ACCESS_KEY=your-secret-access-key
AWS_REGION=ap-southeast-1

# JWT authentication
JWT_SECRET_KEY=your-secret-key
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Install Dependencies

### Install Poetry

Install Poetry to manage your virtual environment:

```bash
curl -sSL https://install.python-poetry.org | python3 -
```

Verify the installation was successful:

```bash
poetry --version
```

## Managing Virtual Environments

To activate the virtual environment, navigate to the Poetry project directory and run:

```bash
poetry env activate
```

Install all project dependencies into a Poetry-managed virtual environment:

```bash
poetry install
```

## Start PostgreSQL

Start the PostgreSQL database container in the background:

```bash
docker compose up -d
```

## Run Database Migrations

Apply all pending Alembic migrations to initialize the database schema:

```bash
alembic upgrade head
```

## Start the Dev Server

Launch the FastAPI development server with hot-reload:

```bash
fastapi dev services/main.py
```

---

# Poetry Setup & Usage Guide

## Managing Dependencies

Install package as specified in `pyproject.toml`:

```bash
poetry install
```

Add a new dependency:

```bash
poetry add <PACKAGE_NAME>
```

Add a new development dependency:

```bash
poetry add --dev <PACKAGE_NAME>
```

Remove a dependency:

```bash
poetry remove <PACKAGE_NAME>
```

Update all dependencies or a specific package:

```bash
poetry update
poetry update <PACKAGE_NAME>
```

Regenerate the lockfile without installing:

```bash
poetry lock
```

## To run tests

```bash
pytest
```

## Setting Up a Formatter

Install the `Black Formatter` extension in VSCode, then create a `.vscode/settings.json` file with the following configuration:

```json
{
  "[python]": {
    "editor.defaultFormatter": "ms-python.black-formatter",
    "editor.formatOnSave": true
  },
  "python.languageServer": "Pylance",
  "python.analysis.autoImportCompletions": true,
  "python.analysis.typeCheckingMode": "basic",
  "python.analysis.indexing": true
}
```

# Alembic Setup & Usage Guide

## Initialize Alembic Project

Run the following command to initialize a new Alembic project:

```bash
alembic init alembic
```

## Connecting Alembic to Your Database

Add `ALEMBIC_MIGRATION_DATABASE_URL` to your `.env` file, then edit `alembic/env.py` with the following changes:

Use `load_dotenv()` to load environment variables from the `.env` file, then read the database URL and pass it to the Alembic config:

```python
DATABASE_URL = os.getenv("ALEMBIC_MIGRATION_DATABASE_URL")
if DATABASE_URL:
    config.set_main_option("sqlalchemy.url", DATABASE_URL)
```

## Configuring Model Metadata

In `alembic/env.py`, update the `target_metadata` variable to point to your SQLAlchemy `Base.metadata` (imported from your models) so Alembic can detect schema changes:

```python
target_metadata = Base.metadata
```

Import all models into `alembic/env.py` to allow autogenerate migration script to work:

```python
from services.identity.infrastructure.db.postgres.sql_alchemy.entity_model import (
    UserModel,
)
```

## Creating a Migration Script

Run the following command to autogenerate a migration script. Always manually review the generated file to confirm the changes are correct before applying:

```bash
alembic revision --autogenerate -m "Initial migration"
```

## Applying the Migration

Run the following command to apply all pending migrations:

```bash
alembic upgrade head
```

## Rolling Back the Migration

Run the following command to revert the most recent migration:

```bash
alembic downgrade -1
```
