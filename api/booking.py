from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.booking import BookingRequest
from models.bookings import Booking
from services.booking import extract_booking

router = APIRouter(
    prefix="/booking",
    tags=["Booking"]
)

@router.get("/")
def booking_home():
    return {"message": "Booking API - POST to /booking/ to create booking"}

@router.post("/")
def create_booking(
    data: BookingRequest,
    db: Session = Depends(get_db)
):
    if not data.text or len(data.text.strip()) < 5:
        raise HTTPException(status_code=400, detail="Text must be at least 5 characters")

    booking_data = extract_booking(data.text)

    if "error" in booking_data:
        raise HTTPException(status_code=400, detail=booking_data["error"])

    try:
        booking = Booking(
            name=booking_data["name"],
            email=booking_data["email"],
            interview_date=booking_data["date"],
            interview_time=booking_data["time"]
        )

        db.add(booking)
        db.commit()
        db.refresh(booking)

        return {
            "message": "Booking created successfully",
            "data": {
                "id": booking.id,
                "name": booking.name,
                "email": booking.email,
                "interview_date": booking.interview_date,
                "interview_time": booking.interview_time
            }
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=f"Invalid data format: {str(e)}")
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to create booking: {str(e)}")