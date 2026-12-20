# FastAPI Todo API

A RESTful Todo API built with **FastAPI**, **PostgreSQL**, and **SQLAlchemy**. This project provides task management functionality, including CRUD operations, pagination, filtering, searching, and sorting.

This project is being developed incrementally as a practical backend engineering project.

## Features

### Task Management
- Create new tasks
- Retrieve all tasks
- Retrieve a task by ID
- Update an entire task
- Partially update a task
- Delete tasks

### Query Capabilities
- Pagination using `skip` and `limit`
- Filter tasks by status
- Search tasks by title
- Sort tasks by creation date

### Database
- PostgreSQL database
- SQLAlchemy ORM
- Database migrations with Alembic
- Environment-based configuration

### Task Statuses

Tasks support three statuses:

- `pending`
- `in_progress`
- `completed`

## Tech Stack

- **Python**
- **FastAPI**
- **PostgreSQL**
- **SQLAlchemy**
- **Pydantic**
- **Alembic**
- **Uvicorn**
- **Psycopg**

## Project Structure

```text
fastapi-todo-api/
│
├── app/
│   ├── api/
│   │   └── tasks.py
│   │
│   ├── core/
│   │   └── config.py
│   │
│   ├── db/
│   │   └── database.py
│   │
│   ├── models/
│   │   ├── enums.py
│   │   └── task.py
│   │
│   ├── schemas/
│   │   └── task.py
│   │
│   └── main.py
│
├── migrations/
│   └── versions/
│
├── tests/
│
├── .env.example
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ifarshadh7/fastapi-todo-api.git
cd fastapi-todo-api
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root based on `.env.example`.

Configure your PostgreSQL connection:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5433/todo_db
```

Replace `YOUR_PASSWORD` with your PostgreSQL password and adjust the host and port if necessary.

### 5. Create the database

Make sure PostgreSQL is running, then create the database:

```sql
CREATE DATABASE todo_db;
```

### 6. Run database migrations

```bash
alembic upgrade head
```

### 7. Start the development server

```bash
uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

## API Documentation

FastAPI automatically generates interactive API documentation.

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Database health check |
| POST | `/tasks/` | Create a task |
| GET | `/tasks/` | Retrieve tasks |
| GET | `/tasks/{task_id}` | Retrieve a task by ID |
| PUT | `/tasks/{task_id}` | Fully update a task |
| PATCH | `/tasks/{task_id}` | Partially update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

### Query Parameters

The task listing endpoint supports:

| Parameter | Description | Default |
|---|---|---|
| `skip` | Number of records to skip | `0` |
| `limit` | Maximum number of records | `10` |
| `task_status` | Filter by task status | None |
| `search` | Search by task title | None |
| `sort_order` | Sort by creation date (`asc` or `desc`) | `desc` |

Example:

```http
GET /tasks/?task_status=pending&search=FastAPI&sort_order=desc&skip=0&limit=10
```

## Database Migrations

Alembic is used to manage database schema changes.

Create a new migration:

```bash
alembic revision --autogenerate -m "migration description"
```

Apply migrations:

```bash
alembic upgrade head
```

Rollback one migration:

```bash
alembic downgrade -1
```

## Development Roadmap

Planned improvements:

- [ ] Refactor into a service-based architecture
- [ ] Improve exception handling and validation
- [ ] Add automated tests with Pytest
- [ ] Implement user registration and authentication
- [ ] Add JWT-based authorization
- [ ] Associate tasks with individual users
- [ ] Add Docker and Docker Compose
- [ ] Set up CI/CD
- [ ] Deploy the application

## Project Status

**Current version:** `0.1.0`

This project is actively under development.

## License

This project is currently intended as a personal learning and portfolio project. A formal license will be added in a future release.