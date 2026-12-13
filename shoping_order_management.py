import threading

class Order:
    def __init__(self, oid, name, qty, stock):
        self.oid = oid
        self.name = name
        self.qty = qty
        self.stock = stock
        
import threading

class Order:
    def __init__(self, oid, name, qty, stock):
        self.oid = oid
        self.name = name
        self.qty = qty
        self.stock = stock
        self.status = "Pending"
        self.lock = threading.Lock()

    # Place order function
    def place_order(self):
        with self.lock:
            if not self.oid.isdigit():
                raise ValueError("Invalid Order ID")

            if self.name.strip() == "":
                raise ValueError("Product name cannot be empty")

            if self.qty <= 0:
                raise ValueError("Quantity must be greater than 0")

            if self.stock < 0:
                raise ValueError("Stock cannot be negative")

            if self.qty > self.stock:
                raise ValueError("Insufficient stock")

            self.status = "Confirmed"
            print("\nOrder placed successfully")

    # Update stock function
    def update_stock(self):
        with self.lock:
            if self.status == "Confirmed":
                self.stock = self.stock - self.qty
                print("\nStock updated successfully")
            else:
                print("\nOrder not confirmed. Stock not updated")

    # Display order function
    def display_order(self):
        print("\n----- Order Details -----")
        print("Order ID:", self.oid)
        print("Product Name:", self.name)
        print("Quantity:", self.qty)
        print("Available Stock:", self.stock)
        print("Order Status:", self.status)
        print("-------------------------")

try:
    oid = input("Enter Order ID: ")

    if not oid.isdigit():
        raise ValueError("Enter a valid digit Order ID")

    name = input("Enter Product Name: ")
    qty = int(input("Enter Quantity: "))
    stock = int(input("Enter Available Stock: "))

    o = Order(oid, name, qty, stock)

    t1 = threading.Thread(target=o.place_order)
    t2 = threading.Thread(target=o.update_stock)

    t1.start()
    t1.join()

    t2.start()
    t2.join()

    o.display_order()

except ValueError as e:
    print("Error:", e)

    #place order function
    def place_order(self):
        if not self.oid.isdigit():
            raise ValueError("Invalid Order ID")

        if self.qty <= 0:
            raise ValueError("Quantity must be greater than 0")

        if self.qty > self.stock:
            raise ValueError("Insufficient stock")

        print("\nOrder placed successfully")

    #update stock function
    def update_stock(self):
        self.stock = self.stock - self.qty
        print("\nStock updated successfully")

    #display order function
    def display_order(self):
        print("\nOrder ID:", self.oid)
        print("Product Name:", self.name)
        print("Quantity:", self.qty)
        print("Available Stock:", self.stock)

try:
    oid = (input("Enter Order ID: "))
    if not oid.isdigit():
        raise ValueError("Enter the digit value ")
        
    name = input("Enter Product Name: ")
    qty = int(input("Enter Quantity: "))
    stock = int(input("Enter Available Stock: "))

    o = Order(oid, name, qty, stock)

    t1 = threading.Thread(target=o.place_order)
    t2 = threading.Thread(target=o.update_stock)

    t1.start()
    t1.join()

    t2.start()
    t2.join()

    o.display_order()

except ValueError as e:
    print("Error:", e)
