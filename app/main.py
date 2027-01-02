from fastapi import FastAPI, status

from app.schemas import WebhookEvent

app = FastAPI(title="hookrelay-ops")


@app.post("/webhooks/events", status_code=status.HTTP_202_ACCEPTED)
def receive_event(event: WebhookEvent):
    return {"message": "Event received", "event_id": event.event_id}