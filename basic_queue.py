
# Customer Queue Management System

class Queue:

    def __init__(self):
        self.queue = []  # Empty queue


    # 1. ENQUEUE - Add customer at the end
    def enqueue(self, customer):

        self.queue.append(customer)

        print("Customer added successfully!")


    # 2. DEQUEUE - Remove customer from the front
    def dequeue(self):

        if len(self.queue) == 0:
            print("Queue is empty!")
            return

        removed = self.queue.pop(0)

        print("Removed Customer:", removed)


    # 3. PEEK - Display the first customer
    def peek(self):

        if len(self.queue) == 0:
            print("Queue is empty!")
            return

        print("Next Customer:", self.queue[0])


    # 4. INSERT - Insert customer at a specific position
    def insert(self, position, customer):

        if position < 0 or position > len(self.queue):
            print("Invalid position!")
            return

        self.queue.insert(position, customer)

        print("Customer inserted successfully!")


    # 5. DELETE - Delete customer from a specific position
    def delete(self, position):

        if position < 0 or position >= len(self.queue):
            print("Invalid position!")
            return

        removed = self.queue.pop(position)

        print("Deleted Customer:", removed)


    # 6. SEARCH - Search for a customer
    def search(self, customer):

        if customer in self.queue:
            print("Customer found!")
        else:
            print("Customer not found!")


    # 7. COUNT - Count total customers
    def count(self):

        print("Total Customers:", len(self.queue))


    # 8. DISPLAY - Display all customers
    def display(self):

        if len(self.queue) == 0:
            print("Queue is empty!")
            return

        print("\n--- Customer Queue ---")

        # Display customers from front to rear
        for customer in self.queue:
            print(customer)


# MAIN PROGRAM
obj = Queue()

while True:

    print("\n===== CUSTOMER QUEUE MANAGEMENT =====")
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Peek")
    print("4. Insert")
    print("5. Delete")
    print("6. Search")
    print("7. Count")
    print("8. Display")
    print("9. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        customer = input("Enter Customer Name: ")
        obj.enqueue(customer)

    elif choice == 2:

        obj.dequeue()

    elif choice == 3:

        obj.peek()

    elif choice == 4:

        position = int(input("Enter Position: "))
        customer = input("Enter Customer Name: ")
        obj.insert(position, customer)

    elif choice == 5:

        position = int(input("Enter Position: "))
        obj.delete(position)

    elif choice == 6:

        customer = input("Enter Customer Name to Search: ")
        obj.search(customer)

    elif choice == 7:

        obj.count()

    elif choice == 8:

        obj.display()

    elif choice == 9:

        print("Thank you!")
        break

    else:

        print("Invalid choice! Please try again.")
