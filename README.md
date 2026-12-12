# Quest API

A beginner-friendly REST API built using Python and FastAPI.

## Features
- POST /quests creates a quest.
- GET /quests/{quest_id} retrieves a quest.
- Hearts validation: only 1 to 3.
- HTTP 404 for unknown quest IDs.

## Technologies
Python, FastAPI, Pydantic and Uvicorn.

## Installation
pip install -r requirements.txt

## Run
uvicorn main:app --reload

## Testing
Open /docs to test the API.
