import threading


#Patient class
class Patient:
    def __init__(self, patient_id, name, disease):
        self.patient_id = patient_id
        self.name = name
        self.disease = disease

    # Registration function
    def registration(self):
        print("\n_Patient Registration_")
        print("Patient ID:", self.patient_id)
        print("Patient Name:", self.name)
        print("Disease Name:", self.disease)

    # Consultation function
    def consultation(self):
        print("\n_Consultation_")
        print("Patient", self.name, "is under consultation.")


try:
    # Accept patient details
    patient_id = input("Enter Patient ID: ")
    if not patient_id.isdigit():
        raise ValueError("Patient is not numeric.")

    name = input("Enter Patient Name: ")
    if name.strip() == "":
        raise ValueError("Patient Name cannot empty.")

    disease = input("Enter Disease Name: ")
    if disease.strip() == "":
        raise ValueError("Disease Name cannot be empty.")

    # Create the petient class object
    p = Patient(patient_id, name, disease)

    # Create thread
    t1 = threading.Thread(target=p.registration)
    t2 = threading.Thread(target=p.consultation)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

except ValueError as e:
    print("Error:", e)

except Exception as e:
    print("Unexpected Error:", e)
