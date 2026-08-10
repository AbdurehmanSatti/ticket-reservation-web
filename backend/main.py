from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from reservation_manager import ReservationManager

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

manager = ReservationManager()


class BookingRequest(BaseModel):
    seat_number: int
    customer_name: str


@app.post("/book")
def book_ticket(request: BookingRequest):
    return manager.book_ticket(request.seat_number, request.customer_name)


@app.post("/cancel/{seat_number}")
def cancel_ticket(seat_number: int):
    return manager.cancel_ticket(seat_number)


@app.post("/reallocate")
def reallocate():
    return manager.reallocate()


@app.get("/seats")
def get_seats():
    return {"seats": manager.get_seats()}


@app.get("/waiting-list")
def get_waiting_list():
    return {"waiting_list": manager.get_waiting_list()}


@app.get("/cancellations")
def get_cancellations():
    return {"cancellations": manager.get_cancellations()}


@app.get("/search/{seat_number}")
def search_ticket(seat_number: int):
    customer = manager.search_ticket(seat_number)
    if customer:
        return {"found": True, "customer_name": customer}
    return {"found": False}