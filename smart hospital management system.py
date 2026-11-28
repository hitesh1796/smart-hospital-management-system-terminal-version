class Person:
    def __init__(self,name,age,phone_no):
        self.name = name
        self.age = age
        self.phone_no = phone_no

class Patient(Person):
    def __init__(self,name,age,phone_no,patient_id,disease,blood_group):
        super().__init__(name,age,phone_no)
        self.patient_id = patient_id
        self.disease = disease
        self.blood_group = blood_group   

class Doctor(Person):
    def __init__(self,name,age,phone_no,doctor_id,specification,consultant_fee):
        super().__init__(name,age,phone_no)
        self.doctor_id = doctor_id
        self.specification = specification
        self.consultant_fee = consultant_fee
   
class Appointment:
    def __init__(self,appointment_id,patient1,doctor1,date,time):
        self.appointment_id = appointment_id
        self.patient = patient1
        self.doctor = doctor1
        self.date = date
        self.time = time 
        self.status = "Booked"

class Room:
    def __init__(self,room_no,room_type):
        self.room_number = room_no
        self.room_type = room_type
        self.is_available = True 
        self.patient = None 

    def admit_patient(self,patient):
        if self.is_available:
            self.patient = patient
            self.is_available = False
        else:
            print("Room is already occupied!!")

    def discharge_patient(self):
        if self.patient != None:
            self.patient = None 
            self.is_available = True
        else:
            print("Room is already empty!!")

class Billing:
    def __init__(self,bill_id,patient,doctor_fee,room_charge,medicine_charge):
        self.bill_id = bill_id
        self.patient = patient 
        self.doctor_fee = doctor_fee
        self.room_charge = room_charge
        self.medicine_charge = medicine_charge
        self.total_bill = self.doctor_fee + self.room_charge + self.medicine_charge
        self.payment_status = "unpaid"

    def make_payment(self):
        if self.payment_status == "unpaid" :
            self.payment_status = "paid"
            print("your payment is confirmed!!")

class Hospital:
    def __init__(self,name):
        self.name = name
        self.patients = []
        self.doctors = []
        self.appointments = []
        self.rooms = []
        self.bills = []

    def add_patient(self,patient):
        self.patients.append(patient)
        print("Patient added successfully!")

    def add_doctor(self,doctor):
        self.doctors.append(doctor)
        print("Doctor added successfully!")

    def book_appointment(self,appointment):
        self.appointments.append(appointment)
        print("Appointment booked successfully!")

    def add_room(self,room):
        self.rooms.append(room)
        print("room added successfully!")

    def generate_bill(self,bill):
        self.bills.append(bill)
        print("Bill generated succesfully!")

    def show_patients(self):
        for patient in self.patients:
            print(patient.name,patient.patient_id)

    def show_doctors(self):
        for doctor in self.doctors:
            print(doctor.name, doctor.specification)

    def show_appointments(self):
        for appointment in self.appointments:
            print(
                appointment.appointment_id,
                appointment.patient.name,
                appointment.doctor.name,
                appointment.date,
                appointment.time,
                appointment.status
              )

    def show_rooms(self):
        for room in self.rooms:
            print(room.room_number,room.room_type,room.is_available)
        else:
            print("No Patient Registered!")

    def Cancel_appointment(self,appointment_id):
        for appointment in self.appointments:
            if appointment.appointment_id == appointment_id:
                if appointment.status == "Booked":
                    appointment.status = "Cancelled"
                    print("Appointment cancelled successfully!")
                    return
                else:
                    print("Appointment is already cancelled!")
                    return
        else:
            print("Appointment not found")

hospital = Hospital("Smart Care Hospital")
room1 = Room(101,"general")
hospital.add_room(room1)

while True:
    print("==== SMART HOSPITAL MANAGEMENT SYSTEM ====")
    print("1. Add Patient")
    print("2. Add Doctor")
    print("3. Book Appointment")
    print("4. Show Patients")
    print("5. Show Doctors")
    print("6. Show Appointments")
    print("7. Room Management")
    print("8. Generate Bill")
    print("9. Cancel Appointment")
    print("10. Exit")
    choice = input("enter your choice: ")
    print("You selected: ",choice )

    if choice == "1":
        name = input("Enter Patient Name: ")
        age = int(input("Enter Patient age: "))
        phone_no = input("Enter Patient's number: ")
        patient_id = input("Enter Patient's id: ")
        disease = input("Enter Patient's Disease: ")
        blood_group = input("Enter Patient's Blood Group: ")
        patient1 = Patient(name,age,phone_no,patient_id,disease,blood_group)
        hospital.add_patient(patient1)

    elif choice == "2":
        name = input("Enter Doctor's Name: ")
        age = int(input("Enter Doctor's age: "))
        phone_no = (input("Enter Doctor's number: "))
        doctor_id = input("Enter Doctor's id: ")
        specification = input("Enter Doctor's specification: ")
        consultant_fee = float(input("Enter Doctor's consultant fee: "))
        doctor1 = Doctor(name,age,phone_no,doctor_id,specification,consultant_fee)
        hospital.add_doctor(doctor1)

    elif choice == "3":
        appointment_id = input("enter appointment id: ")
        patient_id = input("Enter Patient id: ")
        doctor_id = input("Enter Doctor id: ")
        appoint_date = input("Enter appointment date:")
        appoint_time = input("Enter appointment time:")
        patient_obj = None
        doctor_obj = None 
        for patient in hospital.patients:
            if patient_id == patient.patient_id :
                patient_obj = patient
                break
        if patient_obj is None:
            print("First Register the patient id !!")


        for doctor in hospital.doctors:
            if doctor_id == doctor.doctor_id:
                doctor_obj = doctor
                break
        if doctor_obj is None:
            print("Doctor id not matched,Please register the doctor id !!")

        if patient_obj is not None and doctor_obj is not None:
            print("Both Found !! Appointment can be booked.")
            appointment1 = Appointment(appointment_id,patient_obj,doctor_obj,appoint_date,appoint_time)
            hospital.book_appointment(appointment1)

            
    elif choice == "4":
        hospital.show_patients()
    elif choice == "5":
        hospital.show_doctors()
    elif choice == "6":
        hospital.show_appointments()
    elif choice == "7":
        print("1. View Rooms")
        print("2. Admit Patient")
        print("3. Discharge Patient")
        print("4. Check Availability")
        room_choice = input("Enter your choice:")
        if room_choice == "1":
            hospital.show_rooms()

        elif room_choice == "2":
            room_number = int(input("Enter room number:"))
            patient_id = input("Enter patient ID:")
            room_obj = None
            patient_obj = None
            for room in hospital.rooms:
                if room.room_number == room_number:
                    room_obj = room
                    break

            for patient in hospital.patients:
                if patient.patient_id == patient_id:
                    patient_obj = patient
                    break

            if room_obj is None:
                print("Room not found!")
            elif patient_obj is None:
                print("Patient not registered!")
            else:
                room_obj.admit_patient(patient_obj)

        elif room_choice == "3":
            room_number = int(input("Enter room number:"))

            for room in hospital.rooms:
                if room.room_number == room_number:
                    room.discharge_patient()
                    break
            else:
                print("Room not found!")
                   
        elif room_choice == "4":
            room_number = int(input("Enter room number: "))
            for room in hospital.rooms:
                if room.room_number == room_number:
                    if room.is_available:
                        print("Room is available!")
                    else:
                        print("Room is occupied!")
                    break
            else:
                print("Room not found!")
        
        
    elif choice == "8":
        patient_id = input("Enter Patient ID:")
        patient_obj = None
        for patient in hospital.patients:
            if patient.patient_id == patient_id:
                patient_obj = patient
                break
        if patient_obj is None:
                print("Patient not registered!")
        else:
            doctor_fee = float(input("Enter Doctor's fee: "))
            room_charge = float(input("Enter Room Charges:"))
            medicine_charge = float(input("Enter Medicine Charges:"))
            bill_id = input("Enter Bill ID:")
            bill1 = Billing(bill_id,patient_obj,doctor_fee,room_charge,medicine_charge)
            print("Total bill:", bill1.total_bill)
            hospital.generate_bill(bill1)

            print("\n\t----Bill----\n")
            print("Doctor's fee      :\t",doctor_fee)
            print("Room_charge       :\t",room_charge)
            print("Medicine Charge   :\t",medicine_charge)
            print("\nTotal Bill        :\t",bill1.total_bill)
            payment_choice = input("would you like to do payment(yes/no):").lower()
            if payment_choice == "yes":
                bill1.make_payment()
                print("Payment Status:",bill1.payment_status)
            else:
                print("Payment Status:",bill1.payment_status)

    elif choice == "9":
        appointment_id = input("Enter Appointment ID:")
        hospital.cancel_appointment(appointment_id)    
    elif choice == "10":
        print("Exiting Hospital Management System")
    else:
        print("Invalid choice! Please try again.")

    if choice == "10":
        break




# patient1 = patient("hitesh",20,34567,143,"dengue","A+")
# doctor1 = doctor("german", 49, 987654,"D101", "Cardiologist", 500)
# appointment1 = appointment("A101",patient1,doctor1,"2026-11-25","9:00")

# room1.admit_patient(patient1)
# print(room1.is_available)

# room1.discharge_patient()
# print(room1.is_available)

# bill1 = billing(1201,patient1,500,2000,2500)
# print("total bill =", bill1.total_bill)
# bill1.make_payment()
# print("Updated Status:",bill1.payment_status)

# hospital.add_patient(patient1)
# hospital.add_doctor(doctor1)
# hospital.book_appointment(appointment1)

# hospital.generate_bill(bill1)

# hospital.show_patients()
# hospital.show_doctors()
# hospital.show_appointments()