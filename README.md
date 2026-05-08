# Mercari API Service

*[Tiếng Việt](README.vi.md)*

This is a lightweight FastAPI service that acts as a wrapper around the `mercapi` library. It provides a simple HTTP interface to interact with Mercari Japan, allowing you to check the status of specific items and search for items by keywords.

## Features

*   **Item Status Check (`POST /item`)**: Retrieve the current status (e.g., on sale, sold out) of multiple Mercari items simultaneously by providing their URLs.
*   **Search Items (`GET /search`)**: Search for items on Mercari using keywords, with an optional filter to only show items currently on sale.
*   **Dockerized**: Fully containerized for easy development and production deployment.

## Prerequisites

*   Docker
*   Docker Compose

## Running the Application

### Development Mode

To run the service locally for development (with hot-reloading using volume mapping):

```bash
docker-compose up -d --build
```

The API will be available at `http://localhost:8080`.

### Production Mode

To run the service in a production-like environment using the pre-built image:

```bash
docker-compose -f docker-compose.prod.yml up -d
```

*(Note: The production compose file expects an external network named `shared-network` to exist. You may need to create it first using `docker network create shared-network`)*.

## API Documentation

Once the application is running, you can access the automatically generated interactive API documentation (Swagger UI) at:
*   **http://localhost:8080/docs**

### Endpoints

#### 1. Check Item Status
*   **URL:** `/item`
*   **Method:** `POST`
*   **Description:** Retrieves the status of a batch of items.

**Request Body Example:**
```json
[
  {
    "url": "https://jp.mercari.com/item/m1234567890",
    "row_number": 1,
    "item": "T-shirt",
    "facebook": "user_facebook_link"
  }
]
```

**Response Example:**
```json
[
  {
    "url": "https://jp.mercari.com/item/m1234567890",
    "row_number": 1,
    "item": "T-shirt",
    "facebook": "user_facebook_link",
    "status": "ITEM_STATUS_ON_SALE"
  }
]
```

#### 2. Search Items
*   **URL:** `/search`
*   **Method:** `GET`
*   **Description:** Searches for items based on a query string.

**Query Parameters:**
*   `query` (string, required): The search keyword.
*   `on_sale` (boolean, optional, default: `false`): If `true`, filters results to only include items currently on sale.

**Request Example:**
```
GET /search?query=pokemon&on_sale=true
```

**Response Example:**
```json
{
  "num_found": 150,
  "items": [
    {
      "name": "Pokemon Card Pikachu",
      "price": "1500",
      "url": "https://jp.mercari.com/item/m0987654321"
    }
  ]
}
```

## Tech Stack
*   [FastAPI](https://fastapi.tiangolo.com/) - Web framework
*   [Pydantic](https://docs.pydantic.dev/) - Data validation
*   [Mercapi](https://github.com/marcin-chwedczuk/mercapi) - Unofficial Mercari Japan API wrapper
*   [Uvicorn](https://www.uvicorn.org/) - ASGI web server
