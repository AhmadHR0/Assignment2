"""
Main Entry Point for Healthcare Clinic Management System
This file provides the main interface to run the system
"""

# Import all required classes
from clinic_file import Clinic, Department
from patient_file import Patient
from doctor_file import Doctor
from staff_file import Staff
from appointment_file import Appointment
from medical_record_file import Visit, MedicalRecord
from prescription_file import Prescription, Medication
from laboratory_file import LabOrder, LabResult
from billing_file import Insurance, Invoice, Payment

# Import test cases
from test_cases_file import run_all_tests

def display_menu():
    """Display the main menu"""
    # Print menu header
    print("\n" + "============================================================")
    print("ROYAL CARE CLINIC MANAGEMENT SYSTEM")
    print("============================================================")
    # Print menu options
    print("1. Run All Test Cases")
    print("2. Create New Patient")
    print("3. Create New Doctor")
    print("4. Create New Staff Member")
    print("5. Book Appointment")
    print("6. View Clinic Information")
    print("7. Exit")
    print("============================================================")

def create_sample_clinic():
    """Create a sample clinic with departments"""
    # Create clinic object
    clinic = Clinic(
        "Royal Care Clinic",
        "123 Healthcare Avenue, Medical City",
        ["555-0100", "555-0101"],
        "info@royalcare.com",
        "www.royalcare.com"
    )
    
    # Create departments
    dept1 = Department(1, "General Practice", "Mon-Fri: 8:00 AM - 6:00 PM")
    dept2 = Department(2, "Cardiology", "Mon-Fri: 9:00 AM - 5:00 PM")
    dept3 = Department(3, "Pediatrics", "Mon-Sat: 8:00 AM - 4:00 PM")
    dept4 = Department(4, "Laboratory", "Mon-Sun: 7:00 AM - 10:00 PM")
    dept5 = Department(5, "Pharmacy", "Mon-Sun: 8:00 AM - 10:00 PM")
    
    # Add departments to clinic
    clinic.add_department(dept1)
    clinic.add_department(dept2)
    clinic.add_department(dept3)
    clinic.add_department(dept4)
    clinic.add_department(dept5)
    
    # Return clinic object
    return clinic

def main():
    """Main function to run the system"""
    # Print welcome message
    print("\n" + "============================================================")
    print("WELCOME TO ROYAL CARE CLINIC MANAGEMENT SYSTEM")
    print("============================================================")
    print("\nInitializing system:")
    
    # Create sample clinic
    clinic = create_sample_clinic()
    
    # Initialize storage lists
    patients = []
    doctors = []
    staff_members = []
    appointments = []
    
    # Print system ready message
    print("System initialized successfully!")
    
    # Main loop
    while True:
        # Display menu
        display_menu()
        
        # Get user choice
        choice = input("\nEnter your choice (1-7): ")
        
        # Process user choice
        if choice == "1":
            # Run all test cases
            print("\nRunning all test cases:")
            print("============================================================")
            run_all_tests()
            
        elif choice == "2":
            # Create new patient
            print("\n--- CREATE NEW PATIENT ---")
            # Get patient details
            patient_id = int(input("Enter Patient ID: "))
            name = input("Enter Patient Name: ")
            dob = input("Enter Date of Birth (YYYY-MM-DD): ")
            contact = input("Enter Contact Number: ")
            address = input("Enter Address: ")
            
            # Create patient object
            patient = Patient(patient_id, name, dob, contact, address)
            
            # Add to patients list
            patients.append(patient)
            
            # Print success message
            print("\nPatient created successfully!")
            print(patient)
            
        elif choice == "3":
            # Create new doctor
            print("\n--- CREATE NEW DOCTOR ---")
            # Get doctor details
            doctor_id = int(input("Enter Doctor ID: "))
            name = input("Enter Doctor Name: ")
            specialty = input("Enter Specialty: ")
            qualifications = input("Enter Qualifications: ")
            contact = input("Enter Contact Number: ")
            
            # Create doctor object
            doctor = Doctor(doctor_id, name, specialty, qualifications, contact)
            
            # Add to doctors list
            doctors.append(doctor)
            
            # Print success message
            print("\nDoctor created successfully!")
            print(doctor)
            
        elif choice == "4":
            # Create new staff member
            print("\n--- CREATE NEW STAFF MEMBER ---")
            # Get staff details
            staff_id = int(input("Enter Staff ID: "))
            name = input("Enter Staff Name: ")
            # Display role options
            print("\nAvailable Roles:")
            print("1. NURSE")
            print("2. RECEPTIONIST")
            print("3. LAB_TECHNICIAN")
            print("4. PHARMACIST")
            print("5. ADMIN")
            role_choice = input("Select Role (1-5): ")
            
            # Map choice to role
            role_map = {
                "1": "NURSE",
                "2": "RECEPTIONIST",
                "3": "LAB_TECHNICIAN",
                "4": "PHARMACIST",
                "5": "ADMIN"
            }
            role = role_map.get(role_choice, "RECEPTIONIST")
            
            department = input("Enter Department: ")
            contact = input("Enter Contact Number: ")
            
            # Create staff object
            staff = Staff(staff_id, name, role, department, contact)
            
            # Add to staff list
            staff_members.append(staff)
            
            # Print success message
            print("\nStaff member created successfully!")
            print(staff)
            
        elif choice == "5":
            # Book appointment
            print("\n--- BOOK APPOINTMENT ---")
            
            # Check if patients and doctors exist
            if len(patients) == 0:
                print("No patients found! Please create a patient first.")
                continue
            
            if len(doctors) == 0:
                print("No doctors found! Please create a doctor first.")
                continue
            
            # Display available patients
            print("\nAvailable Patients:")
            for i in range(len(patients)):
                # Print patient info
                print(str(i + 1) + ". " + patients[i].get_name() + " (ID: " + str(patients[i].get_patient_id()) + ")")
            
            # Get patient selection
            patient_index = int(input("\nSelect Patient (1-" + str(len(patients)) + "): ")) - 1
            selected_patient = patients[patient_index]
            
            # Display available doctors
            print("\nAvailable Doctors:")
            for i in range(len(doctors)):
                # Print doctor info
                print(str(i + 1) + ". " + doctors[i].get_name() + " (" + doctors[i].get_specialty() + ")")
            
            # Get doctor selection
            doctor_index = int(input("\nSelect Doctor (1-" + str(len(doctors)) + "): ")) - 1
            selected_doctor = doctors[doctor_index]
            
            # Get appointment details
            date = input("\nEnter Appointment Date (YYYY-MM-DD): ")
            time = input("Enter Appointment Time (HH:MM): ")
            duration = int(input("Enter Duration (minutes): "))
            
            # Generate appointment ID
            appointment_id = 3000 + len(appointments) + 1
            
            # Create appointment
            appointment = Appointment(
                appointment_id,
                selected_patient,
                selected_doctor,
                date,
                time,
                duration
            )
            
            # Add to appointments list
            appointments.append(appointment)
            
            # Add to patient and doctor
            selected_patient.add_appointment(appointment)
            selected_doctor.add_appointment(appointment)
            
            # Print success message
            print("\nAppointment booked successfully!")
            print(appointment)
            
        elif choice == "6":
            # View clinic information
            print("\n--- CLINIC INFORMATION ---")
            print(clinic)
            
        elif choice == "7":
            # Exit
            print("\nThank you for using Royal Care Clinic Management System!")
            print("Goodbye!")
            break
            
        else:
            # Invalid choice
            print("\nInvalid choice! Please enter a number between 1 and 7.")
        
        # Wait for user to continue
        input("\nPress Enter to continue:")


# Run main function when script is executed
if __name__ == "__main__":
    main()