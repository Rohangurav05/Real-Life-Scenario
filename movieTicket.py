try:
    # Accept customer name
    name = input("Enter customer name: ")
    if name.isdigit():
            raise ValueError("Enter the alphabets only")
    if name.strip() == "":
        raise ValueError("Customer name not empty.")
        
    #accept number of tickets
    tickets = int(input("Enter number of tickets: "))
    if tickets <= 0:
        raise ValueError("Number of tickets must greater than 0.")
        
    #accept the ticket price
    price = float(input("Enter ticket price: "))
    if price <= 0:
        raise ValueError("Ticket price must greater than 0.")

    # Calculate total cost
    total = tickets * price

    # Display booking details
    print("\n_Movie Ticket Booking_")
    print("Customer Name:", name)
    print("Number of Tickets:", tickets)
    print("Ticket Price: ", price)
    print("Total Cost: ", total)

except ValueError as e:
    print("Error:", e)

except Exception:
    print("Invalid input type.")
