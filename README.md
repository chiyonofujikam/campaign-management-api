# FastAPI Campaign Management API

A RESTful API built with FastAPI for managing campaigns, following the MVC (Model-View-Controller) architectural pattern. This project demonstrates clean code organization with separation of concerns.

## Features

- ✅ Full CRUD operations for campaigns
- ✅ MVC architecture for maintainable code
- ✅ SQLite database with SQLModel ORM
- ✅ Automatic API documentation (Swagger/OpenAPI)
- ✅ Type-safe request/response models
- ✅ Database auto-initialization with sample data

## Project Structure

```
campaign-management-api/
├── app/
│   ├── __init__.py          # Package initialization
│   ├── models.py            # Data models and schemas (M)
│   ├── controllers.py       # Business logic (C)
│   └── database.py          # Database configuration and session management
├── main.py                  # API routes/views (V)
├── database.db              # SQLite database (auto-generated)
├── pyproject.toml           # Project dependencies
└── README.md               # This file
```

### Architecture Overview

- **Models** (`app/models.py`): Defines data structures including:
  - `Campaign`: Database model for campaigns
  - `CampaignCreate`: Pydantic schema for campaign creation
  - `Response`: Generic response wrapper

- **Controllers** (`app/controllers.py`): Contains business logic:
  - `CampaignController`: Handles all campaign-related operations

- **Views** (`main.py`): FastAPI route handlers that expose the API endpoints

- **Database** (`app/database.py`): Manages database connections, sessions, and initialization

## Requirements

- Python >= 3.13
- FastAPI
- SQLModel
- Uvicorn

## Installation

1. **Clone the repository** (or navigate to the project directory)

2. **Install dependencies** using `uv` (recommended):
   ```bash
   uv sync
   ```

   Or using `pip`:
   ```bash
   pip install -e .
   ```

## Running the Application

Start the development server:

```bash
uvicorn main:app --reload
```

Or if using `uv`:

```bash
uv run uvicorn main:app --reload
```
or

```bash
uv run fastapi dev main.py
```


The API will be available at:
- **API Base URL**: `http://localhost:8000/api/v1`
- **Interactive API Docs**: `http://localhost:8000/docs`
- **Alternative API Docs**: `http://localhost:8000/redoc`

## API Endpoints

All endpoints are prefixed with `/api/v1`.

### Root
- `GET /` - Health check endpoint

### Campaigns

- `GET /campaigns` - Get all campaigns
  - **Response**: `{ "data": [Campaign, ...] }`

- `GET /campaigns/{id}` - Get a specific campaign by ID
  - **Response**: `{ "data": Campaign }`
  - **Errors**: 404 if campaign not found

- `POST /campaigns` - Create a new campaign
  - **Request Body**:
    ```json
    {
      "name": "Campaign Name",
      "due_date": "2025-12-31T00:00:00"
    }
    ```
  - **Response**: `{ "data": Campaign }` (201 Created)

- `PUT /campaigns/{id}` - Update an existing campaign
  - **Request Body**: Same as POST
  - **Response**: `{ "data": Campaign }`
  - **Errors**: 404 if campaign not found

- `DELETE /campaigns/{id}` - Delete a campaign
  - **Response**: 204 No Content
  - **Errors**: 404 if campaign not found

## Example Usage

### Create a Campaign
```bash
curl -X POST "http://localhost:8000/api/v1/campaigns" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Summer Sale 2025",
    "due_date": "2025-06-30T23:59:59"
  }'
```

### Get All Campaigns
```bash
curl "http://localhost:8000/api/v1/campaigns"
```

### Get a Specific Campaign
```bash
curl "http://localhost:8000/api/v1/campaigns/1"
```

### Update a Campaign
```bash
curl -X PUT "http://localhost:8000/api/v1/campaigns/1" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Updated Campaign Name",
    "due_date": "2025-12-31T00:00:00"
  }'
```

### Delete a Campaign
```bash
curl -X DELETE "http://localhost:8000/api/v1/campaigns/1"
```

## Database

The application uses SQLite with SQLModel. The database file (`database.db`) is automatically created on first run. The application also seeds the database with 10 sample campaigns if the database is empty.

## Development

The project follows MVC principles:

- **Separation of Concerns**: Models, controllers, and views are in separate files
- **Single Responsibility**: Each module has a clear, focused purpose
- **Maintainability**: Easy to extend and modify individual components
