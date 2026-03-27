from fastapi import APIRouter, status, HTTPException
from app.schemas import TextCreate, TextOut, TextUpdate
from app.storage import load_data, save_data
import uuid

router = APIRouter(prefix="/api/texts", tags=["texts"])


@router.get("/", response_model=list[TextOut])
def read_texts():
    """Retreave all texts."""
    texts = load_data()
    return texts


@router.get("/{text_id}", response_model=TextOut)
def read_text(text_id: str):
    """Retreave a text by ID."""
    texts = load_data()
    for text in texts:
        if text["id"] == text_id:
            return text
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Text not found")


@router.post("/", response_model=TextOut, status_code=status.HTTP_201_CREATED)
def create_text(payload: TextCreate):
    """Create a new text."""
    texts = load_data()
    new_text = {
        "id": str(uuid.uuid4()),
        "title": payload.title,
        "description": payload.description,
        "priority": payload.priority.value,
        "status": "draft",
    }
    texts.append(new_text)
    save_data(texts)
    return new_text


@router.put("/{text_id}", response_model=TextOut)
def update_text(text_id: str, payload: TextUpdate):
    """Update an existing text."""
    texts = load_data()
    for text in texts:
        if text["id"] == text_id:
            if payload.title is not None:
                text["title"] = payload.title
            if payload.description is not None:
                text["description"] = payload.description
            if payload.priority is not None:
                text["priority"] = payload.priority.value
            if payload.status is not None:
                text["status"] = payload.status.value
            save_data(texts)
            return text
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Text not found")


@router.delete("/{text_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_text(text_id: str):
    """Delete a text by ID."""
    texts = load_data()
    for index, text in enumerate(texts):
        if text["id"] == text_id:
            texts.pop(index)
            save_data(texts)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Text not found")
