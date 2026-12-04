
# Hospital Patient Management System using Priority Queue

class PatientQueue:

    def __init__(self):
        self.queue = []  # Empty queue to store patients


    # 1. ENQUEUE - Add a new patient
    def enqueue(self, pid, name, priority):

        # Store patient details in a list
        patient = [pid, name, priority]

        # Add patient to the queue
        self.queue.append(patient)

        print("Patient added successfully!")


    # 2. DISPLAY NEXT - Show patient with highest priority
    def display_next(self):

        # Check whether queue is empty
        if len(self.queue) == 0:
            print("No patients waiting!")
            return

        # Assume first patient has the highest priority
        highest = self.queue[0]

        # Find the patient with the smallest priority number
        for patient in self.queue:

            if patient[2] < highest[2]:
                highest = patient

        print("\n--- Next Patient to be Treated ---")
        print("Patient ID:", highest[0])
        print("Patient Name:", highest[1])

        if highest[2] == 1:
            print("Priority: Critical")
        elif highest[2] == 2:
            print("Priority: Serious")
        else:
            print("Priority: Normal")


    # 3. DEQUEUE - Remove patient after treatment
    def dequeue(self):

        # Check whether queue is empty
        if len(self.queue) == 0:
            print("No patients available!")
            return

        # Assume first patient has the highest priority
        highest = self.queue[0]
        index = 0

        # Find the highest priority patient
        for i in range(len(self.queue)):

            if self.queue[i][2] < highest[2]:
                highest = self.queue[i]
                index = i

        # Remove the patient from the queue
        removed = self.queue.pop(index)

        print("\nPatient treated successfully!")
        print("Removed Patient ID:", removed[0])
        print("Removed Patient Name:", removed[1])


    # 4. DISPLAY ALL - Show patients in priority order
    def display_all(self):

        # Check whether queue is empty
        if len(self.queue) == 0:
            print("No patients waiting!")
            return

        # Create a copy of the original queue
        temp = self.queue.copy()

        # Sort patients according to priority
        # Priority 1 comes first, then 2 and then 3
        temp.sort(key=lambda patient: patient[2])

        print("\n--- All Waiting Patients ---")

        # Display patients one by one
        for patient in temp:

            print("Patient ID:", patient[0])
            print("Patient Name:", patient[1])

            if patient[2] == 1:
                print("Priority: Critical")
            elif patient[2] == 2:
                print("Priority: Serious")
            else:
                print("Priority: Normal")

            print("----------------------")


# MAIN PROGRAM
obj = PatientQueue()

while True:

    print("\n===== HOSPITAL PATIENT MANAGEMENT =====")
    print("1. Add Patient")
    print("2. Display Next Patient")
    print("3. Remove Patient (Dequeue)")
    print("4. Display All Patients")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        pid = int(input("Enter Patient ID: "))
        name = input("Enter Patient Name: ")

        print("\n1. Critical")
        print("2. Serious")
        print("3. Normal")

        priority = int(input("Enter Priority: "))

        # Check whether priority is valid
        if priority >= 1 and priority <= 3:
            obj.enqueue(pid, name, priority)
        else:
            print("Invalid Priority! Enter 1, 2 or 3.")

    elif choice == 2:

        obj.display_next()

    elif choice == 3:

        obj.dequeue()

    elif choice == 4:

        obj.display_all()

    elif choice == 5:

        print("Thank you!")
        break

    else:

        print("Invalid choice! Please try again.")
