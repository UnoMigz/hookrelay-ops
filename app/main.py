from fastapi import FastAPI

from app.schemas import WebhookEvent

app = FastAPI(title="hookrelay-ops")


@app.post("/webhooks/events")
def receive_event(event: WebhookEvent):
    return {"message": "Event received", "event_id": event.event_id}