"""
Medical Record Management Module
Contains Visit and MedicalRecord classes for managing patient visits and EMR
"""

class Visit:
    """
    Represents a single visit/consultation
    """
    
    def __init__(self, visit_id, appointment):
        """
        Initialize a visit
        visit_id: unique identifier for visit
        appointment: Appointment object linked to this visit
        """
        # Private attribute for visit ID
        self.__visit_id = visit_id
        # Private attribute for appointment
        self.__appointment = appointment
        # Private attribute for visit notes
        self.__visit_notes = ""
        # Private attribute for diagnosis
        self.__diagnosis = ""
        # Private attribute for vitals dictionary
        self.__vitals = {}
        # Private attribute for prescribed medications list
        self.__medications = []
        # Private attribute for lab orders list
        self.__lab_orders = []
        # Private attribute for attachments list
        self.__attachments = []
    
    # Getter for visit ID
    def get_visit_id(self):
        """Returns the visit ID"""
        return self.__visit_id
    
    # Getter for appointment
    def get_appointment(self):
        """Returns the appointment"""
        return self.__appointment
    
    # Getter for visit notes
    def get_visit_notes(self):
        """Returns the visit notes"""
        return self.__visit_notes
    
    # Setter for visit notes
    def set_visit_notes(self, visit_notes):
        """Sets the visit notes"""
        self.__visit_notes = visit_notes
    
    # Getter for diagnosis
    def get_diagnosis(self):
        """Returns the diagnosis"""
        return self.__diagnosis
    
    # Setter for diagnosis
    def set_diagnosis(self, diagnosis):
        """Sets the diagnosis"""
        self.__diagnosis = diagnosis
    
    # Getter for vitals
    def get_vitals(self):
        """Returns the vitals"""
        return self.__vitals
    
    # Method to add vital sign
    def add_vital(self, vital_name, value):
        """Adds a vital sign measurement"""
        # Add vital to vitals dictionary
        self.__vitals[vital_name] = value
    
    # Method to add medication
    def add_medication(self, medication):
        """Adds a medication to the visit"""
        # Append medication to medications list
        self.__medications.append(medication)
    
    # Getter for medications
    def get_medications(self):
        """Returns the list of medications"""
        return self.__medications
    
    # Method to add lab order
    def add_lab_order(self, lab_order):
        """Adds a lab order to the visit"""
        # Append lab order to lab orders list
        self.__lab_orders.append(lab_order)
    
    # Getter for lab orders
    def get_lab_orders(self):
        """Returns the list of lab orders"""
        return self.__lab_orders
    
    # Method to add attachment
    def add_attachment(self, attachment):
        """Adds an attachment to the visit"""
        # Append attachment to attachments list
        self.__attachments.append(attachment)
    
    # Getter for attachments
    def get_attachments(self):
        """Returns the list of attachments"""
        return self.__attachments
    
    # String representation of visit
    def __str__(self):
        """Returns string representation of visit"""
        # Create result string
        result = "========== VISIT RECORD ==========\n"
        # Add visit ID to result
        result = result + "Visit ID: " + str(self.__visit_id) + "\n"
        # Add patient name to result
        result = result + "Patient: " + self.__appointment.get_patient().get_name() + "\n"
        # Add doctor name to result
        result = result + "Doctor: " + self.__appointment.get_doctor().get_name() + "\n"
        # Add date to result
        result = result + "Date: " + self.__appointment.get_date() + "\n"
        # Check if visit notes exist
        if self.__visit_notes:
            # Add visit notes to result
            result = result + "Visit Notes: " + self.__visit_notes + "\n"
        # Check if diagnosis exists
        if self.__diagnosis:
            # Add diagnosis to result
            result = result + "Diagnosis: " + self.__diagnosis + "\n"
        # Check if vitals exist
        if self.__vitals:
            # Add vitals header
            result = result + "Vitals:\n"
            # Loop through each vital
            for vital_name, value in self.__vitals.items():
                # Add vital to result
                result = result + "  " + vital_name + ": " + str(value) + "\n"
        # Check if medications exist
        if self.__medications:
            # Add medications count to result
            result = result + "Medications: " + str(len(self.__medications)) + " prescribed\n"
        # Check if lab orders exist
        if self.__lab_orders:
            # Add lab orders count to result
            result = result + "Lab Orders: " + str(len(self.__lab_orders)) + " ordered\n"
        # Add separator
        result = result + "=================================="
        # Return the final result
        return result


class MedicalRecord:
    """
    Represents the complete Electronic Medical Record for a patient
    """
    
    def __init__(self, patient):
        """
        Initialize medical record
        patient: Patient object
        """
        # Private attribute for patient
        self.__patient = patient
        # Private attribute for visits list
        self.__visits = []
    
    # Getter for patient
    def get_patient(self):
        """Returns the patient"""
        return self.__patient
    
    # Method to add visit
    def add_visit(self, visit):
        """Adds a visit to the medical record"""
        # Append visit to visits list
        self.__visits.append(visit)
    
    # Method to get all visits
    def get_visits(self):
        """Returns all visits"""
        return self.__visits
    
    # Method to get visit by ID
    def get_visit_by_id(self, visit_id):
        """Returns a specific visit by ID"""
        # Loop through all visits
        for visit in self.__visits:
            # Check if visit ID matches
            if visit.get_visit_id() == visit_id:
                # Return the visit
                return visit
        # Return None if not found
        return None
    
    # Method to check access control
    def can_access(self, user, user_type):
        """
        Checks if a user can access this medical record
        user: User object (Patient, Doctor, or Staff)
        user_type: Type of user (PATIENT, DOCTOR, STAFF)
        Returns True if access allowed, False otherwise
        """
        # Check if user type is PATIENT
        if user_type == "PATIENT":
            # Patient can only access their own record
            if user.get_patient_id() == self.__patient.get_patient_id():
                return True
            else:
                return False
        # Check if user type is DOCTOR
        elif user_type == "DOCTOR":
            # Doctors can access all patient records
            return True
        # Check if user type is STAFF
        elif user_type == "STAFF":
            # Check if staff can access EMR based on role
            return user.can_access_emr()
        # Unknown user type
        else:
            return False
    
    # Method to get visit summary with access control
    def get_visit_summary_secure(self, user, user_type):
        """
        Returns visit summary with access control check
        user: User object requesting access
        user_type: Type of user (PATIENT, DOCTOR, STAFF)
        """
        # Check if user has access
        if not self.can_access(user, user_type):
            # Return access denied message
            return "ACCESS DENIED: You do not have permission to view this medical record."
        # User has access, return visit summary
        return self.get_visit_summary()
    
    # Method to get visit summary
    def get_visit_summary(self):
        """Returns a summary of all visits"""
        # Create summary string
        summary = "========== MEDICAL RECORD SUMMARY ==========\n"
        # Add patient name to summary
        summary = summary + "Patient: " + self.__patient.get_name() + "\n"
        # Add total visits count
        summary = summary + "Total Visits: " + str(len(self.__visits)) + "\n"
        # Add separator
        summary = summary + "--------------------------------------------\n"
        # Loop through each visit
        for visit in self.__visits:
            # Add visit ID
            summary = summary + "Visit " + str(visit.get_visit_id()) + " - "
            # Add date
            summary = summary + visit.get_appointment().get_date() + "\n"
            # Check if diagnosis exists
            if visit.get_diagnosis():
                # Add diagnosis
                summary = summary + "  Diagnosis: " + visit.get_diagnosis() + "\n"
        # Add separator
        summary = summary + "============================================"
        # Return summary
        return summary
    
    # String representation of medical record
    def __str__(self):
        """Returns string representation of medical record"""
        # Return visit summary
        return self.get_visit_summary()