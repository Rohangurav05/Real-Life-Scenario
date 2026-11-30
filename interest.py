
# Function to calculate simple interest

def calculate_interest(balance, rate, days):

    time = days / 365

    si = (balance * rate * time) / 100

    return si
