
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Quest API")

quests = {}
next_id = 1

class Quest(BaseModel):
    title: str
    hearts: int = Field(ge=1, le=3)

@app.post("/quests")
def create_quest(quest: Quest):
    global next_id

    new_quest = {
        "id": next_id,
        "title": quest.title,
        "hearts": quest.hearts
    }

    quests[next_id] = new_quest
    next_id += 1

    return {
        "message": "Quest created successfully",
        "quest": new_quest
    }

@app.get("/quests/{quest_id}")
def get_quest(quest_id: int):
    if quest_id not in quests:
        raise HTTPException(
            status_code=404,
            detail="Quest not found"
        )
    return quests[quest_id]
