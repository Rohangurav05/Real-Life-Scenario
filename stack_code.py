
# Book Stack Management System

class Stack:

    def __init__(self):
        self.stack = []  # Empty stack


    # 1. PUSH - Add element at the top
    def push(self, book):

        self.stack.append(book)
        print("Book added successfully!")


    # 2. POP - Remove the top element
    def pop(self):

        if len(self.stack) == 0:
            print("Stack is empty!")
            return

        removed = self.stack.pop()

        print("Removed Book:", removed)


    # 3. PEEK - Display the top element without removing it
    def peek(self):

        if len(self.stack) == 0:
            print("Stack is empty!")
            return

        print("Top Book:", self.stack[-1])


    # 4. INSERT - Insert element at a specific position
    def insert(self, position, book):

        # Check whether position is valid
        if position < 0 or position > len(self.stack):
            print("Invalid position!")
            return

        self.stack.insert(position, book)

        print("Book inserted successfully!")


    # 5. DELETE - Delete element from a specific position
    def delete(self, position):

        if position < 0 or position >= len(self.stack):
            print("Invalid position!")
            return

        removed = self.stack.pop(position)

        print("Deleted Book:", removed)


    # 6. DISPLAY - Display all stack elements
    def display(self):

        if len(self.stack) == 0:
            print("Stack is empty!")
            return

        print("\n--- Book Stack ---")

        # Display from top to bottom
        for i in range(len(self.stack) - 1, -1, -1):
            print(self.stack[i])


    # 7. SEARCH - Search for a particular book
    def search(self, book):

        if book in self.stack:
            print("Book found!")
        else:
            print("Book not found!")


# Main Program
obj = Stack()

while True:

    print("\n BOOK STACK MANAGEMENT ")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Insert")
    print("5. Delete")
    print("6. Display")
    print("7. Search")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        book = input("Enter Book Name: ")
        obj.push(book)

    elif choice == 2:

        obj.pop()

    elif choice == 3:

        obj.peek()

    elif choice == 4:

        position = int(input("Enter Position: "))
        book = input("Enter Book Name: ")
        obj.insert(position, book)

    elif choice == 5:

        position = int(input("Enter Position: "))
        obj.delete(position)

    elif choice == 6:

        obj.display()

    elif choice == 7:

        book = input("Enter Book Name to Search: ")
        obj.search(book)

    elif choice == 8:

        print("Thank you!")
        break

    else:

        print("Invalid choice!")
