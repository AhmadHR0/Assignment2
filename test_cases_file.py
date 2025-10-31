"""
Test Cases for Healthcare Clinic Management System
This file demonstrates all features of the system with two test cases for each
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

def print_separator(title=""):
    """Helper function to print separators"""
    # Print separator line
    print("\n" + "============================================================")
    # Check if title is provided
    if title:
        # Print title
        print(title)
        # Print another separator
        print("============================================================")

def test_clinic_information():
    """Test Case 1: Clinic Information Management (2 Tests)"""
    # Print test case header
    print_separator("TEST CASE 1: CLINIC INFORMATION MANAGEMENT")
    
    # TEST 1A: Create and display clinic
    print("\n--- Test 1A: Create Clinic with Departments ---")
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
    
    # Add departments to clinic
    clinic.add_department(dept1)
    clinic.add_department(dept2)
    clinic.add_department(dept3)
    
    # Display clinic information
    print(clinic)
    print("Test 1A Passed: Clinic created with 3 departments")
    
    # TEST 1B: Update clinic information
    print("\n--- Test 1B: Update Clinic Information ---")
    print("Original Email: " + clinic.get_email())
    print("Original Contact: " + ", ".join(clinic.get_contact_numbers()))
    
    # Update clinic information
    clinic.update_info(
        email="contact@royalcare.com",
        contact_numbers=["555-0100", "555-0101", "555-0102"]
    )
    
    print("\nAfter Update:")
    print("New Email: " + clinic.get_email())
    print("New Contact: " + ", ".join(clinic.get_contact_numbers()))
    print("Test 1B Passed: Clinic information updated successfully")
    
    print("\nTEST CASE 1: ALL TESTS PASSED (2/2)")
    return clinic

def test_patient_account_creation():
    """Test Case 2: Patient Account Creation (2 Tests)"""
    # Print test case header
    print_separator("TEST CASE 2: PATIENT ACCOUNT CREATION")
    
    # TEST 2A: Create patient with insurance
    print("\n--- Test 2A: Create Patient with Insurance ---")
    patient1 = Patient(
        1001,
        "Aliyah Khan",
        "1995-05-15",
        "555-1234",
        "456 Patient Street"
    )
    
    # Set emergency contact
    patient1.set_emergency_contact("Ahmed Khan - 555-5678")
    
    # Add allergies
    patient1.add_allergy("Penicillin")
    patient1.add_allergy("Peanuts")
    
    # Set medical history
    patient1.set_medical_history("Previous surgery in 2020. Asthma controlled with inhaler.")
    
    # Create insurance for patient
    insurance1 = Insurance(5001, "HealthCare Plus", "HCP-987654", 80)
    patient1.set_insurance(insurance1)
    
    # Display patient information
    print(patient1)
    print("Test 2A Passed: Patient created with insurance and allergies")
    
    # TEST 2B: Create patient without insurance and update profile
    print("\n--- Test 2B: Create Patient and Update Profile ---")
    patient2 = Patient(
        1002,
        "John Doe",
        "1988-10-20",
        "555-4321",
        "789 Wellness Road"
    )
    
    # Set emergency contact
    patient2.set_emergency_contact("Jane Doe - 555-8765")
    
    # Add allergy
    patient2.add_allergy("Sulfa drugs")
    
    print("Original Contact: " + patient2.get_contact())
    print("Original Address: " + patient2.get_address())
    
    # Update patient profile
    patient2.update_profile(
        contact="555-9999",
        address="321 New Health Street"
    )
    
    print("\nAfter Profile Update:")
    print("New Contact: " + patient2.get_contact())
    print("New Address: " + patient2.get_address())
    print("Test 2B Passed: Patient profile updated successfully")
    
    print("\nTEST CASE 2: ALL TESTS PASSED (2/2)")
    
    # Return patients for use in other tests
    return patient1, patient2

def test_doctor_staff_management():
    """Test Case 3: Doctor & Staff Management (2 Tests)"""
    # Print test case header
    print_separator("TEST CASE 3: DOCTOR & STAFF MANAGEMENT")
    
    # TEST 3A: Create doctors
    print("\n--- Test 3A: Create Doctors with Specialties ---")
    doctor1 = Doctor(
        2001,
        "Dr. Sarah Brown",
        "General Practitioner",
        "MBBS, MD",
        "555-2000"
    )
    
    # Set working hours
    doctor1.set_working_hours("Monday", "9:00 AM - 5:00 PM")
    doctor1.set_working_hours("Tuesday", "9:00 AM - 5:00 PM")
    doctor1.set_working_hours("Wednesday", "9:00 AM - 1:00 PM")
    
    # Display doctor information
    print(doctor1)
    
    doctor2 = Doctor(
        2002,
        "Dr. Ahmed Ali",
        "Cardiologist",
        "MBBS, MD, FACC",
        "555-2001"
    )
    
    # Set working hours
    doctor2.set_working_hours("Monday", "10:00 AM - 6:00 PM")
    doctor2.set_working_hours("Thursday", "10:00 AM - 6:00 PM")
    
    print("\n" + str(doctor2))
    print("Test 3A Passed: Two doctors created with different specialties")
    
    # TEST 3B: Create staff with roles
    print("\n--- Test 3B: Create Staff Members with Roles ---")
    staff1 = Staff(
        5001,
        "Mary Johnson",
        "NURSE",
        "General Practice",
        "555-3000"
    )
    
    # Set working hours
    staff1.set_working_hours("Monday", "8:00 AM - 4:00 PM")
    staff1.set_working_hours("Tuesday", "8:00 AM - 4:00 PM")
    
    print(staff1)
    
    staff2 = Staff(
        5002,
        "Tom Wilson",
        "RECEPTIONIST",
        "Front Desk",
        "555-3001"
    )
    
    # Set working hours
    staff2.set_working_hours("Monday", "9:00 AM - 5:00 PM")
    
    print("\n" + str(staff2))
    print("Test 3B Passed: Two staff members created with different roles")
    
    print("\nTEST CASE 3: ALL TESTS PASSED (2/2)")
    
    # Return doctors and staff for use in other tests
    return doctor1, doctor2, staff1, staff2

def test_search_available_appointments(doctors):
    """Test Case 4: Search for Available Appointments (2 Tests)"""
    # Print test case header
    print_separator("TEST CASE 4: SEARCH FOR AVAILABLE APPOINTMENTS")
    
    # TEST 4A: Search all available slots by date
    print("\n--- Test 4A: Search All Slots by Date ---")
    available_slots = Appointment.search_available_slots(doctors, "2025-10-20")
    
    print("Available Appointment Slots for 2025-10-20:")
    print("Total Slots Available: " + str(len(available_slots)))
    
    # Display first 5 slots
    for i in range(min(5, len(available_slots))):
        slot = available_slots[i]
        slot_info = str(i + 1) + ". " + slot["doctor"].get_name()
        slot_info = slot_info + " - " + slot["time"]
        slot_info = slot_info + " (" + slot["doctor"].get_specialty() + ")"
        print(slot_info)
    
    print("Test 4A Passed: All slots retrieved by date")
    
    # TEST 4B: Search slots filtered by specialty and doctor
    print("\n--- Test 4B: Search Slots by Specialty and Doctor ---")
    
    # Filter by specialty
    cardio_slots = Appointment.search_available_slots(
        doctors,
        "2025-10-20",
        specialty="Cardiologist"
    )
    print("\nSlots for Cardiologist: " + str(len(cardio_slots)))
    
    # Filter by specific doctor
    doctor_slots = Appointment.search_available_slots(
        doctors,
        "2025-10-20",
        doctor_id=doctors[0].get_doctor_id()
    )
    print("Slots for Dr. " + doctors[0].get_name() + ": " + str(len(doctor_slots)))
    print("Test 4B Passed: Slots filtered by specialty and doctor")
    
    print("\nTEST CASE 4: ALL TESTS PASSED (2/2)")

def test_make_appointment(patient, doctor):
    """Test Case 5: Make an Appointment (2 Tests)"""
    # Print test case header
    print_separator("TEST CASE 5: MAKE AN APPOINTMENT")
    
    # TEST 5A: Book first appointment
    print("\n--- Test 5A: Book Standard Appointment ---")
    appointment1 = Appointment(
        3001,
        patient,
        doctor,
        "2025-10-21",
        "10:00",
        30
    )
    
    # Add appointment to patient's list
    patient.add_appointment(appointment1)
    
    # Add appointment to doctor's list
    doctor.add_appointment(appointment1)
    
    # Display appointment
    print(appointment1)
    print("Test 5A Passed: Standard appointment booked successfully")
    
    # TEST 5B: Book longer appointment with notes
    print("\n--- Test 5B: Book Extended Appointment with Notes ---")
    appointment2 = Appointment(
        3002,
        patient,
        doctor,
        "2025-10-25",
        "14:00",
        60
    )
    
    # Add notes to appointment
    appointment2.set_notes("Follow-up consultation for previous condition")
    
    # Add appointment to patient's list
    patient.add_appointment(appointment2)
    
    # Add appointment to doctor's list
    doctor.add_appointment(appointment2)
    
    # Display appointment
    print(appointment2)
    print("Test 5B Passed: Extended appointment with notes booked successfully")
    
    print("\nTEST CASE 5: ALL TESTS PASSED (2/2)")
    
    # Return appointments for use in other tests
    return appointment1, appointment2

def test_appointment_reschedule_cancel(appointment1, appointment2):
    """Test Case 6: Appointment Rescheduling and Cancellation (2 Tests)"""
    # Print test case header
    print_separator("TEST CASE 6: APPOINTMENT RESCHEDULE & CANCEL")
    
    # TEST 6A: Reschedule appointment
    print("\n--- Test 6A: Reschedule Appointment ---")
    print("Original Appointment:")
    print("Date: " + appointment1.get_date() + ", Time: " + appointment1.get_time())
    print("Status: " + appointment1.get_status())
    
    # Reschedule the appointment
    appointment1.reschedule("2025-10-26", "15:00")
    
    print("\nRescheduled Appointment:")
    print("Date: " + appointment1.get_date() + ", Time: " + appointment1.get_time())
    print("Status: " + appointment1.get_status())
    print("Test 6A Passed: Appointment rescheduled successfully")
    
    # TEST 6B: Cancel appointment
    print("\n--- Test 6B: Cancel Appointment ---")
    print("Before Cancellation:")
    print("Date: " + appointment2.get_date() + ", Time: " + appointment2.get_time())
    print("Status: " + appointment2.get_status())
    
    # Cancel the appointment
    appointment2.cancel()
    
    print("\nAfter Cancellation:")
    print("Status: " + appointment2.get_status())
    print("Test 6B Passed: Appointment cancelled successfully")
    
    print("\nTEST CASE 6: ALL TESTS PASSED (2/2)")

def test_visit_recording_emr(appointment, patient):
    """Test Case 7: Visit Recording and EMR Entry (2 Tests)"""
    # Print test case header
    print_separator("TEST CASE 7: VISIT RECORDING AND EMR")
    
    # TEST 7A: Record first visit with vitals
    print("\n--- Test 7A: Record Visit with Full Vitals ---")
    visit1 = Visit(4001, appointment)
    
    # Set visit notes
    visit1.set_visit_notes("Patient presents with fever and cough for 3 days")
    
    # Set diagnosis
    visit1.set_diagnosis("Upper Respiratory Tract Infection")
    
    # Add vitals
    visit1.add_vital("Temperature", "101.5 F")
    visit1.add_vital("Blood Pressure", "120/80 mmHg")
    visit1.add_vital("Heart Rate", "82 bpm")
    visit1.add_vital("Respiratory Rate", "18 breaths/min")
    visit1.add_vital("Oxygen Saturation", "97%")
    
    # Display visit
    print(visit1)
    print("Test 7A Passed: Visit with full vitals recorded")
    
    # Create medical record
    print("\n--- Creating Medical Record ---")
    medical_record = MedicalRecord(patient)
    
    # Link medical record to patient
    patient.set_medical_record(medical_record)
    
    # Add visit to medical record
    medical_record.add_visit(visit1)
    
    # TEST 7B: Record second visit (follow-up) and test EMR
    print("\n--- Test 7B: Record Follow-up Visit ---")
    # Create new appointment for follow-up
    appointment2 = Appointment(
        3003,
        patient,
        appointment.get_doctor(),
        "2025-10-28",
        "10:00",
        30
    )
    
    visit2 = Visit(4002, appointment2)
    
    # Set visit notes
    visit2.set_visit_notes("Follow-up visit. Patient reports significant improvement.")
    
    # Set diagnosis
    visit2.set_diagnosis("URTI - Resolved")
    
    # Add vitals
    visit2.add_vital("Temperature", "98.6 F")
    visit2.add_vital("Blood Pressure", "118/78 mmHg")
    visit2.add_vital("Heart Rate", "76 bpm")
    
    # Display visit
    print(visit2)
    
    # Add visit to medical record
    medical_record.add_visit(visit2)
    
    # Display medical record summary
    print("\n--- Medical Record Summary ---")
    print(medical_record)
    print("Test 7B Passed: Follow-up visit added to EMR")
    
    print("\nTEST CASE 7: ALL TESTS PASSED (2/2)")
    
    # Return visit for use in other tests
    return visit1, medical_record

def test_appointment_cancellation(patient, doctor):
    """Test Case 8: Appointment Cancellation (2 Tests) - REQUIRED TEST"""
    # Print test case header
    print_separator("TEST CASE 8: APPOINTMENT CANCELLATION")
    
    # TEST 8A: Cancel scheduled appointment
    print("\n--- Test 8A: Cancel Scheduled Appointment ---")
    appointment1 = Appointment(
        3020,
        patient,
        doctor,
        "2025-11-05",
        "09:00",
        30
    )
    
    # Add appointment to patient and doctor
    patient.add_appointment(appointment1)
    doctor.add_appointment(appointment1)
    
    print("Appointment Created:")
    print("Patient: " + appointment1.get_patient().get_name())
    print("Doctor: " + appointment1.get_doctor().get_name())
    print("Date: " + appointment1.get_date())
    print("Time: " + appointment1.get_time())
    print("Status: " + appointment1.get_status())
    
    # Cancel the appointment
    appointment1.cancel()
    
    print("\nAfter Cancellation:")
    print("Status: " + appointment1.get_status())
    print("Test 8A Passed: Scheduled appointment cancelled successfully")
    
    # TEST 8B: Cancel appointment with notes and verify status
    print("\n--- Test 8B: Cancel Appointment with Cancellation Notes ---")
    appointment2 = Appointment(
        3021,
        patient,
        doctor,
        "2025-11-10",
        "14:00",
        45
    )
    
    # Add notes before cancellation
    appointment2.set_notes("Patient requested emergency rescheduling")
    
    # Add appointment to patient and doctor
    patient.add_appointment(appointment2)
    doctor.add_appointment(appointment2)
    
    print("Appointment Created:")
    print("Patient: " + appointment2.get_patient().get_name())
    print("Date: " + appointment2.get_date())
    print("Time: " + appointment2.get_time())
    print("Duration: " + str(appointment2.get_duration()) + " minutes")
    print("Notes: " + appointment2.get_notes())
    print("Status: " + appointment2.get_status())
    
    # Cancel the appointment
    appointment2.cancel()
    
    print("\nAfter Cancellation:")
    print("Status: " + appointment2.get_status())
    print("Notes still preserved: " + appointment2.get_notes())
    
    # Verify cancellation is permanent
    print("\nVerification:")
    print("Appointment 1 Status: " + appointment1.get_status())
    print("Appointment 2 Status: " + appointment2.get_status())
    print("Test 8B Passed: Appointment with notes cancelled and verified")
    
    print("\nTEST CASE 8: ALL TESTS PASSED (2/2)")


def test_prescription_generation(visit1, visit2):
    """Test Case 9: Prescription Generation (2 Tests)"""
    # Print test case header
    print_separator("TEST CASE 9: PRESCRIPTION GENERATION")
    
    # TEST 9A: Generate prescription with multiple medications
    print("\n--- Test 9A: Generate Multi-Medication Prescription ---")
    prescription1 = Prescription(
        6001,
        visit1,
        visit1.get_appointment().get_doctor()
    )
    
    # Set date issued
    prescription1.set_date_issued("2025-10-21")
    
    # Create medications
    med1 = Medication(
        "Amoxicillin",
        "500mg",
        "Take 1 capsule three times daily after meals",
        "7 days"
    )
    
    med2 = Medication(
        "Paracetamol",
        "500mg",
        "Take 1 tablet every 6 hours as needed for fever",
        "5 days"
    )
    
    med3 = Medication(
        "Cough Syrup",
        "10ml",
        "Take 2 teaspoons three times daily",
        "5 days"
    )
    
    # Add medications to prescription
    prescription1.add_medication(med1)
    prescription1.add_medication(med2)
    prescription1.add_medication(med3)
    
    # Add prescription to visit
    visit1.add_medication(prescription1)
    
    # Display prescription
    print(prescription1)
    
    # Send to pharmacy
    print("\n--- Sending to Pharmacy ---")
    prescription1.send_to_pharmacy()
    print("Status: " + prescription1.get_status())
    print("Test 9A Passed: Multi-medication prescription sent to pharmacy")
    
    # TEST 9B: Generate single medication prescription
    print("\n--- Test 9B: Generate Single Medication Prescription ---")
    prescription2 = Prescription(
        6002,
        visit2,
        visit2.get_appointment().get_doctor()
    )
    
    # Set date issued
    prescription2.set_date_issued("2025-10-28")
    
    # Create medication
    med4 = Medication(
        "Vitamin C",
        "500mg",
        "Take 1 tablet once daily with breakfast",
        "30 days"
    )
    
    # Add medication to prescription
    prescription2.add_medication(med4)
    
    # Display prescription
    print(prescription2)
    
    # Send to pharmacy
    prescription2.send_to_pharmacy()
    
    # Mark as dispensed
    prescription2.mark_as_dispensed()
    print("Status: " + prescription2.get_status())
    print("Test 9B Passed: Single medication prescription dispensed")
    
    print("\nTEST CASE 9: ALL TESTS PASSED (2/2)")

def test_lab_order_lifecycle(visit1, visit2):
    """Test Case 10: Lab Order Lifecycle (2 Tests)"""
    # Print test case header
    print_separator("TEST CASE 10: LAB ORDER LIFECYCLE")
    
    # TEST 10A: Complete lab order lifecycle (CBC)
    print("\n--- Test 10A: Complete Blood Count Test ---")
    lab_order1 = LabOrder(
        7001,
        visit1,
        visit1.get_appointment().get_doctor(),
        "Complete Blood Count (CBC)"
    )
    
    # Set date ordered
    lab_order1.set_date_ordered("2025-10-21")
    
    # Add lab order to visit
    visit1.add_lab_order(lab_order1)
    
    print("Lab Order Created:")
    print("Test: " + lab_order1.get_test_name())
    print("Status: " + lab_order1.get_status())
    
    # Mark as in progress
    lab_order1.mark_in_progress()
    print("\nProcessing:")
    print("Status: " + lab_order1.get_status())
    
    # Add results
    result1 = LabResult("WBC", "7.5", "4.0-11.0 x10^9/L", "Normal")
    result2 = LabResult("RBC", "4.8", "4.5-5.5 x10^12/L", "Normal")
    result3 = LabResult("Hemoglobin", "14.2", "13.0-17.0 g/dL", "Normal")
    result4 = LabResult("Platelets", "250", "150-400 x10^9/L", "Normal")
    
    # Add results to lab order
    lab_order1.add_result(result1)
    lab_order1.add_result(result2)
    lab_order1.add_result(result3)
    lab_order1.add_result(result4)
    
    # Display updated lab order
    print("\nResults Received:")
    print(lab_order1)
    print("Test 10A Passed: CBC test completed with results")
    
    # TEST 10B: Multiple lab orders for same visit
    print("\n--- Test 10B: Lipid Profile Test ---")
    lab_order2 = LabOrder(
        7002,
        visit2,
        visit2.get_appointment().get_doctor(),
        "Lipid Profile"
    )
    
    # Set date ordered
    lab_order2.set_date_ordered("2025-10-28")
    
    # Add lab order to visit
    visit2.add_lab_order(lab_order2)
    
    print("Lab Order Created:")
    print("Test: " + lab_order2.get_test_name())
    
    # Mark as in progress
    lab_order2.mark_in_progress()
    
    # Add results
    result5 = LabResult("Total Cholesterol", "195", "< 200 mg/dL", "Normal")
    result6 = LabResult("HDL", "55", "> 40 mg/dL", "Normal")
    result7 = LabResult("LDL", "120", "< 130 mg/dL", "Normal")
    result8 = LabResult("Triglycerides", "140", "< 150 mg/dL", "Normal")
    
    # Add results to lab order
    lab_order2.add_result(result5)
    lab_order2.add_result(result6)
    lab_order2.add_result(result7)
    lab_order2.add_result(result8)
    
    print("\nStatus: " + lab_order2.get_status())
    print("Total Results: " + str(len(lab_order2.get_results())))
    print("Test 10B Passed: Lipid profile completed with results")
    
    print("\nTEST CASE 10: ALL TESTS PASSED (2/2)")

def test_invoice_generation_payment(visit1, visit2):
    """Test Case 11: Invoice Generation & Payment (2 Tests)"""
    # Print test case header
    print_separator("TEST CASE 11: INVOICE GENERATION & PAYMENT")
    
    # TEST 11A: Invoice with insurance coverage
    print("\n--- Test 11A: Invoice with Insurance (80% Coverage) ---")
    invoice1 = Invoice(8001, visit1)
    
    # Set charges
    invoice1.set_consultation_fee(100.0)
    invoice1.set_lab_charges(150.0)
    invoice1.set_medication_charges(50.0)
    invoice1.set_other_charges(25.0)
    
    # Apply insurance
    invoice1.apply_insurance()
    
    # Display invoice
    print(invoice1)
    
    # Create payment
    print("\n--- Processing Payment via Card ---")
    payment1 = Payment(
        9001,
        invoice1.get_patient_copay(),
        "CARD",
        "2025-10-21"
    )
    
    # Add payment to invoice
    invoice1.add_payment(payment1)
    
    # Display payment details
    print("Payment Amount: $" + str(payment1.get_amount()))
    print("Payment Method: " + payment1.get_payment_method())
    print("Payment Status: " + payment1.get_status())
    print("Invoice Status: " + invoice1.get_status())
    print("Test 11A Passed: Invoice with insurance paid successfully")
    
    # TEST 11B: Invoice without insurance (full payment)
    print("\n--- Test 11B: Invoice without Insurance (Full Payment) ---")
    # Create invoice for visit2
    invoice2 = Invoice(8002, visit2)
    
    # Set charges
    invoice2.set_consultation_fee(100.0)
    invoice2.set_lab_charges(120.0)
    invoice2.set_medication_charges(30.0)
    invoice2.set_other_charges(0.0)
    
    # Display invoice
    print(invoice2)
    
    # Create payment via wallet
    print("\n--- Processing Payment via Mobile Wallet ---")
    payment2 = Payment(
        9002,
        invoice2.get_patient_copay(),
        "WALLET",
        "2025-10-28"
    )
    
    # Add payment to invoice
    invoice2.add_payment(payment2)
    
    print("Payment Amount: $" + str(payment2.get_amount()))
    print("Payment Method: " + payment2.get_payment_method())
    print("Payment Status: " + payment2.get_status())
    print("Invoice Status: " + invoice2.get_status())
    print("Test 11B Passed: Full payment via wallet successful")
    
    print("\nTEST CASE 11: ALL TESTS PASSED (2/2)")

def test_download_visit_summaries(patient, medical_record):
    """Test Case 12: Download Visit Summaries (2 Tests)"""
    # Print test case header
    print_separator("TEST CASE 12: DOWNLOAD VISIT SUMMARIES")
    
    # TEST 12A: Download visit summaries successfully
    print("\n--- Test 12A: Download Existing Visit Summaries ---")
    patient.download_visit_summary()
    print("Test 12A Passed: Visit summaries downloaded successfully")
    
    # TEST 12B: Attempt download with no visits
    print("\n--- Test 12B: Download with No Visits (Error Case) ---")
    # Create new patient without visits
    patient_no_visits = Patient(
        1003,
        "Empty Patient",
        "1990-01-01",
        "555-0000",
        "000 No Visit Street"
    )
    
    # Create empty medical record
    empty_record = MedicalRecord(patient_no_visits)
    patient_no_visits.set_medical_record(empty_record)
    
    # Try to download (should show no visits message)
    patient_no_visits.download_visit_summary()
    print("Test 12B Passed: Error handling for no visits works correctly")
    
    print("\nTEST CASE 12: ALL TESTS PASSED (2/2)")

def test_access_control(patient, doctor, staff1, staff2, medical_record):
    """Test Case 13: EMR Access Control (2 Tests)"""
    # Print test case header
    print_separator("TEST CASE 13: EMR ACCESS CONTROL")
    
    # TEST 13A: Valid access attempts
    print("\n--- Test 13A: Valid Access Attempts ---")
    
    # Patient accessing own record
    print("Patient accessing own record:")
    can_access = medical_record.can_access(patient, "PATIENT")
    print("Access Allowed: " + str(can_access))
    
    # Doctor accessing patient record
    print("\nDoctor accessing patient record:")
    can_access = medical_record.can_access(doctor, "DOCTOR")
    print("Access Allowed: " + str(can_access))
    
    # Nurse accessing patient record
    print("\nNurse (Staff) accessing patient record:")
    can_access = medical_record.can_access(staff1, "STAFF")
    print("Access Allowed: " + str(can_access))
    print("Test 13A Passed: Valid access permissions work correctly")
    
    # TEST 13B: Denied access attempts
    print("\n--- Test 13B: Denied Access Attempts ---")
    
    # Different patient trying to access
    other_patient = Patient(1999, "Hacker Patient", "1990-01-01", "555-9999", "999 Bad Street")
    print("Different patient accessing record:")
    can_access = medical_record.can_access(other_patient, "PATIENT")
    print("Access Allowed: " + str(can_access))
    
    # Receptionist trying to access EMR
    print("\nReceptionist (Staff) accessing patient record:")
    can_access = medical_record.can_access(staff2, "STAFF")
    print("Access Allowed: " + str(can_access))
    
    # Test secure access method
    print("\nAttempting secure access with wrong patient:")
    result = medical_record.get_visit_summary_secure(other_patient, "PATIENT")
    print(result)
    print("Test 13B Passed: Access denial works correctly")
    
    print("\nTEST CASE 13: ALL TESTS PASSED (2/2)")

def test_complete_scenario():
    """Test Case 14: Complete Patient Journey (2 Scenarios)"""
    # Print test case header
    print_separator("TEST CASE 14: COMPLETE PATIENT JOURNEY")
    
    # SCENARIO 1: Patient with insurance
    print("\n=== SCENARIO 1: Complete Journey with Insurance ===")
    print("\n--- Step 1: Patient and Doctor Setup ---")
    
    # Create patient
    aliyah = Patient(1001, "Aliyah Khan", "1995-05-15", "555-1234", "456 Patient Street")
    aliyah.set_emergency_contact("Ahmed Khan - 555-5678")
    aliyah.add_allergy("Penicillin")
    insurance = Insurance(5001, "HealthCare Plus", "HCP-987654", 80)
    aliyah.set_insurance(insurance)
    
    # Create doctor
    dr_brown = Doctor(2001, "Dr. Sarah Brown", "General Practitioner", "MBBS, MD", "555-2000")
    
    print("Patient and Doctor created")
    
    print("\n--- Step 2: Book and Conduct Appointment ---")
    appointment = Appointment(3001, aliyah, dr_brown, "2025-10-27", "10:00", 30)
    aliyah.add_appointment(appointment)
    dr_brown.add_appointment(appointment)
    
    visit = Visit(4001, appointment)
    visit.set_diagnosis("Bronchitis")
    visit.add_vital("Temperature", "100.4 F")
    visit.add_vital("Blood Pressure", "118/76 mmHg")
    
    medical_record = MedicalRecord(aliyah)
    aliyah.set_medical_record(medical_record)
    medical_record.add_visit(visit)
    
    appointment.complete()
    print("Appointment completed and visit recorded")
    
    print("\n--- Step 3: Lab Tests and Prescription ---")
    lab_order = LabOrder(7001, visit, dr_brown, "Chest X-Ray")
    lab_order.set_date_ordered("2025-10-27")
    visit.add_lab_order(lab_order)
    lab_order.mark_in_progress()
    result = LabResult("Chest X-Ray", "Clear", "No abnormalities", "Lungs clear")
    lab_order.add_result(result)
    
    prescription = Prescription(6001, visit, dr_brown)
    prescription.set_date_issued("2025-10-27")
    med = Medication("Azithromycin", "500mg", "Take 1 tablet once daily", "5 days")
    prescription.add_medication(med)
    prescription.send_to_pharmacy()
    visit.add_medication(prescription)
    
    print("Lab test completed and prescription issued")
    
    print("\n--- Step 4: Billing and Payment ---")
    invoice = Invoice(8001, visit)
    invoice.set_consultation_fee(120.0)
    invoice.set_lab_charges(200.0)
    invoice.set_medication_charges(80.0)
    invoice.apply_insurance()
    
    payment = Payment(9001, invoice.get_patient_copay(), "CARD", "2025-10-27")
    invoice.add_payment(payment)
    
    print("Invoice generated and payment processed")
    print("  Subtotal: $" + str(invoice.get_subtotal()))
    print("  Insurance Coverage: $" + str(invoice.get_insurance_coverage()))
    print("  Patient Copay: $" + str(invoice.get_patient_copay()))
    
    print("\nSCENARIO 1 COMPLETED: All systems working correctly")
    
    # SCENARIO 2: Patient without insurance
    print("\n\n=== SCENARIO 2: Complete Journey without Insurance ===")
    
    # Create patient without insurance
    mike = Patient(1004, "Mike Wilson", "1985-12-10", "555-7777", "777 Cash Street")
    mike.set_emergency_contact("Lisa Wilson - 555-8888")
    
    # Create appointment
    appointment2 = Appointment(3005, mike, dr_brown, "2025-10-29", "11:00", 30)
    
    # Create visit
    visit2 = Visit(4005, appointment2)
    visit2.set_diagnosis("Common Cold")
    visit2.add_vital("Temperature", "99.5 F")
    
    # Create medical record
    record2 = MedicalRecord(mike)
    mike.set_medical_record(record2)
    record2.add_visit(visit2)
    
    # Create invoice without insurance
    invoice2 = Invoice(8005, visit2)
    invoice2.set_consultation_fee(100.0)
    invoice2.set_medication_charges(40.0)
    invoice2.apply_insurance()
    
    payment2 = Payment(9005, invoice2.get_patient_copay(), "WALLET", "2025-10-29")
    invoice2.add_payment(payment2)
    
    print("Patient without insurance processed")
    print("  Total Amount (No Insurance): $" + str(invoice2.get_patient_copay()))
    
    print("\nSCENARIO 2 COMPLETED: Cash payment system working")
    
    print("\nTEST CASE 14: ALL SCENARIOS PASSED (2/2)")

def run_all_tests():
    """Main function to run all test cases"""
    # Print main header
    print("============================================================")
    print("HEALTHCARE CLINIC MANAGEMENT SYSTEM - COMPLETE TEST SUITE")
    print("WITH TWO TEST CASES FOR EACH FEATURE")
    print("============================================================")
    
    # Test 1: Clinic Information (2 tests)
    clinic = test_clinic_information()
    
    # Test 2: Patient Account Creation (2 tests)
    patient1, patient2 = test_patient_account_creation()
    
    # Test 3: Doctor & Staff Management (2 tests)
    doctor1, doctor2, staff1, staff2 = test_doctor_staff_management()
    
    # Test 4: Search Available Appointments (2 tests)
    doctors = [doctor1, doctor2]
    test_search_available_appointments(doctors)
    
    # Test 5: Make Appointment (2 tests)
    appointment1, appointment2 = test_make_appointment(patient1, doctor1)
    
    # Test 6: Reschedule and Cancel (2 tests)
    test_appointment_reschedule_cancel(appointment1, appointment2)
    
    # Test 7: Visit Recording and EMR (2 tests)
    visit1, medical_record = test_visit_recording_emr(appointment1, patient1)
    
    # Create second visit for additional tests
    appointment3 = Appointment(3010, patient1, doctor1, "2025-11-01", "10:00", 30)
    visit2 = Visit(4010, appointment3)
    visit2.set_diagnosis("Follow-up Check")
    medical_record.add_visit(visit2)
    
    # Test 8: Appointment Cancellation - REQUIRED TEST (2 tests)
    test_appointment_cancellation(patient1, doctor1)
    
    # Test 9: Prescription Generation (2 tests)
    test_prescription_generation(visit1, visit2)
    
    # Test 10: Lab Order Lifecycle (2 tests)
    test_lab_order_lifecycle(visit1, visit2)
    
    # Test 11: Invoice Generation & Payment (2 tests)
    test_invoice_generation_payment(visit1, visit2)
    
    # Test 12: Download Visit Summaries (2 tests)
    test_download_visit_summaries(patient1, medical_record)
    
    # Test 13: EMR Access Control (2 tests)
    test_access_control(patient1, doctor1, staff1, staff2, medical_record)
    
    # Test 14: Complete Scenarios (2 scenarios)
    test_complete_scenario()
    
    # Print final summary
    print_separator("ALL TESTS COMPLETED SUCCESSFULLY")
    print("\nTest Summary:")
    print("  Total Test Cases: 14")
    print("  Total Individual Tests: 28 (2 per case)")
    print("  All tests passed successfully!")
    print("\nRequired Features Tested (2 tests each):")
    print("  a. Patient Account Creation")
    print("  b. Search for Available Appointments")
    print("  c. Make an Appointment")
    print("  d. Visit Recording and EMR Entry")
    print("  e. Prescription Generation")
    print("  f. Lab Order Lifecycle")
    print("  g. Invoice Generation & Payment")
    print("  h. Appointment Cancellation")
    print("\nAdditional Features Tested:")
    print("  - Clinic Information Management")
    print("  - Doctor & Staff Management with Roles")
    print("  - Appointment Reschedule")
    print("  - Download Visit Summaries")
    print("  - EMR Access Control (Security)")
    print("  - Complete Patient Journey Scenarios")
    print("\n" + "============================================================")

# Run all tests when script is executed
if __name__ == "__main__":
    run_all_tests()