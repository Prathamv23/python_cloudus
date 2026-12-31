# Week 10 — FastAPI Written Answers

## 1. Why do database operations live in a separate file from routes?

Routes handle incoming HTTP requests and send responses to the client, while CRUD functions handle operations like creating, reading, updating, and deleting data. Keeping them separate makes the code easier to understand, maintain, and test. It also allows us to change the database logic without making major changes to the routes.

## 2. What does `response_model` actually do in FastAPI?

`response_model` defines the structure of the response that an API endpoint should return. FastAPI checks the returned data against the given Pydantic model, converts it into JSON-compatible data, and makes sure the response follows the expected structure. It also helps generate the API documentation automatically.

## 3. What happens if the returned object contains extra fields that are not defined in the `response_model`?

If the returned object contains extra fields that are not included in the response model, FastAPI normally removes those fields from the response. For example, if a ticket contains an internal note but the `TicketOut` schema does not include it, the client will not receive that field. This helps prevent unnecessary or private information from being exposed.

## 4. Where does the `/docs` page come from in FastAPI?

FastAPI automatically generates API documentation using the routes, HTTP methods, request parameters, and Pydantic schemas defined in the application. It creates an OpenAPI schema at `/openapi.json`, which Swagger UI uses to display the interactive documentation at `/docs`. We can use this page to test API endpoints without needing a separate API testing tool.