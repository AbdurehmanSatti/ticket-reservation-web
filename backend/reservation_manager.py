from data_structures import CircularLinkedList, TicketQueue, CancellationStack, BinaryTree
import database


class ReservationManager:
    """Combines the in-memory data structures with database persistence.
    On startup, loads existing data from the database back into the structures.
    Every action updates both the in-memory structure AND the database.
    """

    def __init__(self):
        database.init_db()

        self.seats = CircularLinkedList()
        self.queue = TicketQueue()
        self.stack = CancellationStack()
        self.tree = BinaryTree()

        self._load_from_database()

    def _load_from_database(self):
        for seat_number, customer_name in database.load_all_seats():
            self.seats.allocate_seat(seat_number, customer_name)
            self.tree.add_ticket(seat_number, customer_name)

        for customer_name in database.load_waiting_list():
            self.queue.add_to_waiting_list(customer_name)

        for seat_number in database.load_cancellations():
            self.stack.push_cancellation(seat_number)

    def book_ticket(self, seat_number, customer_name):
        if not self.seats.is_seat_available(seat_number):
            self.queue.add_to_waiting_list(customer_name)
            database.save_to_waiting_list(customer_name)
            return {"status": "waiting_list", "message": f"Seat {seat_number} already taken. Added to waiting list."}

        self.seats.allocate_seat(seat_number, customer_name)
        self.tree.add_ticket(seat_number, customer_name)
        database.save_seat(seat_number, customer_name)
        return {"status": "booked", "message": f"Seat {seat_number} booked for {customer_name}."}

    def cancel_ticket(self, seat_number):
        if self.seats.is_seat_available(seat_number):
            return {"status": "error", "message": "Seat is not currently allocated."}

        self.seats.cancel_seat(seat_number)
        self.stack.push_cancellation(seat_number)
        database.remove_seat(seat_number)
        database.save_cancellation(seat_number)
        return {"status": "cancelled", "message": f"Seat {seat_number} cancelled."}

    def reallocate(self):
        if self.stack.is_empty():
            return {"status": "error", "message": "No cancelled seats to reallocate."}
        if self.queue.is_empty():
            return {"status": "error", "message": "No customers in the waiting list."}

        seat_number = self.stack.pop_cancellation()
        customer_name = self.queue.remove_from_waiting_list()

        self.seats.allocate_seat(seat_number, customer_name)
        self.tree.add_ticket(seat_number, customer_name)

        database.remove_last_cancellation()
        database.save_seat(seat_number, customer_name)
        # Remove that customer from the waiting list table (they were first in line)
        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM waiting_list WHERE customer_name = ? ORDER BY id LIMIT 1", (customer_name,))
        row = cursor.fetchone()
        if row:
            cursor.execute("DELETE FROM waiting_list WHERE id = ?", (row[0],))
            conn.commit()
        conn.close()

        return {"status": "reallocated", "message": f"Seat {seat_number} reallocated to {customer_name}."}

    def get_seats(self):
        return self.seats.get_all_seats()

    def get_waiting_list(self):
        return self.queue.get_all()

    def get_cancellations(self):
        return self.stack.get_all()

    def search_ticket(self, seat_number):
        return self.tree.find_ticket(seat_number)