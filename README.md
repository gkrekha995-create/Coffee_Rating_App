# Coffee Rating Application – Task 3 Solution

## Project Description
This project is a Coffee Rating Application developed using Python, Flask, SQLite, HTML and CSS.

Users can vote for their favourite coffee. Each click increases the vote count stored in the SQLite database.

## Features
- Six coffee items.
- Vote button for every coffee.
- SQLite database stores vote counts.
- Votes remain saved after server restart.
- Coffee items are sorted by votes.
- Highest-voted coffee is highlighted as the leader.
- Unknown coffee IDs return HTTP 404.
- Server returns updated vote counts.

## Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Installation

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python app.py
```

Open your browser:

http://127.0.0.1:5000

## API Endpoints

- GET /items – List all coffees.
- POST /items/<id>/vote – Add one vote to a coffee.

## Database
The application uses SQLite and automatically creates `coffee.db` when started.

## Testing
- Vote counting tested.
- Votes retained after server restart.
- Unknown item returns HTTP 404.
- Items sorted by vote count.

## Submitted Solution
This repository contains the Task 3 Coffee Rating Application solution, including the Flask backend, SQLite database logic, frontend and README documentation.