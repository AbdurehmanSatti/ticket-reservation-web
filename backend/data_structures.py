class Node:
    """A single seat record in the circular linked list."""
    def __init__(self, seat_number, customer_name):
        self.seat_number = seat_number
        self.customer_name = customer_name
        self.next = None


class CircularLinkedList:
    """Tracks allocated seats, same structure as the original C++ version."""

    def __init__(self):
        self.tail = None

    def is_seat_available(self, seat_number):
        if self.tail is None:
            return True
        current = self.tail.next
        while True:
            if current.seat_number == seat_number:
                return False
            current = current.next
            if current == self.tail.next:
                break
        return True

    def allocate_seat(self, seat_number, customer_name):
        new_node = Node(seat_number, customer_name)
        if self.tail is None:
            self.tail = new_node
            self.tail.next = self.tail
        else:
            new_node.next = self.tail.next
            self.tail.next = new_node
            self.tail = new_node

    def cancel_seat(self, seat_number):
        if self.tail is None:
            return False
        current = self.tail.next
        prev = self.tail
        while True:
            if current.seat_number == seat_number:
                if current == current.next:
                    # Only seat in the list
                    self.tail = None
                else:
                    prev.next = current.next
                    if current == self.tail:
                        self.tail = prev
                return True
            prev = current
            current = current.next
            if current == self.tail.next:
                break
        return False

    def get_all_seats(self):
        """Returns a list of (seat_number, customer_name) for every allocated seat."""
        seats = []
        if self.tail is None:
            return seats
        current = self.tail.next
        while True:
            seats.append((current.seat_number, current.customer_name))
            current = current.next
            if current == self.tail.next:
                break
        return seats

class TicketQueue:
    """Waiting list — first customer in line gets served first."""

    def __init__(self):
        self.items = []

    def add_to_waiting_list(self, customer_name):
        self.items.append(customer_name)

    def remove_from_waiting_list(self):
        if self.is_empty():
            return None
        return self.items.pop(0)

    def is_empty(self):
        return len(self.items) == 0

    def get_all(self):
        return list(self.items)


class CancellationStack:
    """Most recently cancelled seat gets reallocated first."""

    def __init__(self):
        self.items = []

    def push_cancellation(self, seat_number):
        self.items.append(seat_number)

    def pop_cancellation(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def is_empty(self):
        return len(self.items) == 0

    def get_all(self):
        return list(self.items)

class TreeNode:
    """A single ticket record in the binary search tree."""
    def __init__(self, ticket_number, customer_name):
        self.ticket_number = ticket_number
        self.customer_name = customer_name
        self.left = None
        self.right = None


class BinaryTree:
    """Stores tickets ordered by ticket number for fast searching."""

    def __init__(self):
        self.root = None

    def add_ticket(self, ticket_number, customer_name):
        self.root = self._insert(self.root, ticket_number, customer_name)

    def _insert(self, node, ticket_number, customer_name):
        if node is None:
            return TreeNode(ticket_number, customer_name)
        if ticket_number < node.ticket_number:
            node.left = self._insert(node.left, ticket_number, customer_name)
        else:
            node.right = self._insert(node.right, ticket_number, customer_name)
        return node

    def find_ticket(self, ticket_number):
        result = self._search(self.root, ticket_number)
        return result.customer_name if result else None

    def _search(self, node, ticket_number):
        if node is None or node.ticket_number == ticket_number:
            return node
        if ticket_number < node.ticket_number:
            return self._search(node.left, ticket_number)
        return self._search(node.right, ticket_number)

    def get_all_in_order(self):
        """Returns a list of (ticket_number, customer_name), sorted by ticket number."""
        results = []
        self._in_order(self.root, results)
        return results

    def _in_order(self, node, results):
        if node is None:
            return
        self._in_order(node.left, results)
        results.append((node.ticket_number, node.customer_name))
        self._in_order(node.right, results)

if __name__ == "__main__":
    seats = CircularLinkedList()
    seats.allocate_seat(101, "Ahmed Khan")
    seats.allocate_seat(102, "Sara Ali")

    queue = TicketQueue()
    queue.add_to_waiting_list("Bilal")
    queue.add_to_waiting_list("Fatima")
    print("Waiting list:", queue.get_all())
    print("Next to be served:", queue.remove_from_waiting_list())

    stack = CancellationStack()
    stack.push_cancellation(101)
    stack.push_cancellation(103)
    print("Cancellation stack:", stack.get_all())
    print("Most recent cancellation:", stack.pop_cancellation())

    tree = BinaryTree()
    tree.add_ticket(101, "Ahmed Khan")
    tree.add_ticket(102, "Sara Ali")
    tree.add_ticket(99, "Bilal")
    print("All tickets in order:", tree.get_all_in_order())
    print("Find ticket 102:", tree.find_ticket(102))
    print("Find ticket 999:", tree.find_ticket(999))