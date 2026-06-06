from pydantic import BaseModel


class BookingRequest(BaseModel):
    text: str