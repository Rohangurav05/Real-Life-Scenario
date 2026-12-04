
# Railway Reservation System using Stack

class RailwayStack:

    def __init__(self):
        self.stack = []  # Empty stack to store ticket IDs


    # 1. Push a ticket ID whenever a ticket is booked
    def push(self, ticket_id):

        # Add ticket ID at the top of the stack
        self.stack.append(ticket_id)

        print("Ticket booked successfully!")


    # 2. Display all booked ticket IDs
    def display(self):

        # Check whether stack is empty
        if len(self.stack) == 0:
            print("No booked tickets available!")
            return

        print("\n--- Booked Ticket IDs ---")

        # Display tickets from latest to oldest
        for ticket in reversed(self.stack):
            print(ticket)


    # 3. Cancel the most recently booked ticket
    # 4. Display the cancelled ticket ID
    def cancel_ticket(self):

        # Check whether stack is empty
        if len(self.stack) == 0:
            print("No tickets available to cancel!")
            return

        # Remove the latest ticket from the stack
        cancelled = self.stack.pop()

        print("Ticket cancelled successfully!")
        print("Cancelled Ticket ID:", cancelled)


    # 5. Search for a particular ticket ID
    def search_ticket(self, ticket_id):

        # Check whether ticket ID exists in stack
        if ticket_id in self.stack:
            print("Ticket found:", ticket_id)
        else:
            print("Ticket not found!")


    # 6. Display total number of booked tickets
    def total_tickets(self):

        # len() returns the total number of elements
        print("Total Booked Tickets:", len(self.stack))


# Main Program
obj = RailwayStack()

while True:

    print("\n===== RAILWAY RESERVATION SYSTEM =====")
    print("1. Book Ticket")
    print("2. Display All Tickets")
    print("3. Cancel Latest Ticket")
    print("4. Search Ticket")
    print("5. Total Booked Tickets")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        ticket_id = int(input("Enter Ticket ID: "))
        obj.push(ticket_id)

    elif choice == 2:

        obj.display()

    elif choice == 3:

        obj.cancel_ticket()

    elif choice == 4:

        ticket_id = int(input("Enter Ticket ID to search: "))
        obj.search_ticket(ticket_id)

    elif choice == 5:

        obj.total_tickets()

    elif choice == 6:

        print("Thank you for using Railway Reservation System!")
        break

    else:

        print("Invalid choice! Please try again.")
