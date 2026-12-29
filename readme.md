# First Project : Expense Management API

## Exercise: Designing an API for Expense Management

### Description

### Two Files are for this Project (one with pydantic and other one without it)

Develop a RESTful API using **FastAPI** that allows users to manage expenses without using a database. All data must be stored in an in-memory Python dictionary.

### Requirements

- Expenses must be stored in a dictionary where each key is the unique numeric ID of an expense.
- Each expense must contain the following fields:
  - `id`: An integer representing the unique identifier of the expense.
  - `description`: A string describing the expense.
  - `amount`: A floating-point number representing the expense amount.

### API Features

The API must support the following CRUD operations:

| HTTP Method | Operation | Description                                     |
| ----------- | --------- | ----------------------------------------------- |
| POST        | Create    | Create a new expense and assign it a unique ID. |
| GET         | Read All  | Retrieve all expenses.                          |
| GET         | Read One  | Retrieve a specific expense by its ID.          |
| PUT         | Update    | Update an existing expense by its ID.           |
| DELETE      | Delete    | Delete an expense by its ID.                    |

### Error Handling

- If an expense with the specified ID does not exist, the API must return an appropriate HTTP status code (e.g., `404 Not Found`).
- Each operation must return an appropriate HTTP status code.

### Submission Guidelines

- The project must be uploaded to GitHub.
- The exercise must be implemented in a dedicated Git branch.
- Submit a `.txt` file containing the GitHub repository URL.
- Additional explanations, if necessary, can also be included in the same text file.
