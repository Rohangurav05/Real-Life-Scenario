
class MovieTicketBooking:

    def __init__(self):
        self.name = ""
        self.tickets = 0
        self.price = 0.0
        self.total = 0.0

    def accept_name(self):
        self.name = input("Enter customer name: ")

        if self.name.isdigit():
            raise ValueError("Enter alphabets only.")

        if self.name.strip() == "":
            raise ValueError("Customer name cannot be empty.")

    def accept_tickets(self):
        self.tickets = int(input("Enter number of tickets: "))

        if self.tickets <= 0:
            raise ValueError("Number of tickets must be greater than 0.")

    def accept_price(self):
        self.price = float(input("Enter ticket price: "))

        if self.price <= 0:
            raise ValueError("Ticket price must be greater than 0.")

    def calculate_total(self):
        self.total = self.tickets * self.price

    def display_details(self):
        print("\n--- Movie Ticket Booking ---")
        print("Customer Name:", self.name)
        print("Number of Tickets:", self.tickets)
        print("Ticket Price:", self.price)
        print("Total Cost:", self.total)

    def book_ticket(self):
        try:
            self.accept_name()
            self.accept_tickets()
            self.accept_price()
            self.calculate_total()
            self.display_details()

        except ValueError as e:
            print("Error:", e)

        except Exception:
            print("Invalid input type.")


booking = MovieTicketBooking()
booking.book_ticket()
