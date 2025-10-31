"""
Prescription Management Module
Contains Prescription and Medication classes
"""

class Medication:
    """
    Represents a single medication in a prescription
    """
    
    def __init__(self, drug_name, dosage, directions, duration):
        """
        Initialize a medication
        drug_name: name of the drug
        dosage: dosage amount
        directions: how to take the medication
        duration: duration of medication (e.g., "7 days")
        """
        # Private attribute for drug name
        self.__drug_name = drug_name
        # Private attribute for dosage
        self.__dosage = dosage
        # Private attribute for directions
        self.__directions = directions
        # Private attribute for duration
        self.__duration = duration
    
    # Getter for drug name
    def get_drug_name(self):
        """Returns the drug name"""
        return self.__drug_name
    
    # Getter for dosage
    def get_dosage(self):
        """Returns the dosage"""
        return self.__dosage
    
    # Getter for directions
    def get_directions(self):
        """Returns the directions"""
        return self.__directions
    
    # Getter for duration
    def get_duration(self):
        """Returns the duration"""
        return self.__duration
    
    # String representation of medication
    def __str__(self):
        """Returns string representation of medication"""
        # Create result string
        result = self.__drug_name + " - " + self.__dosage + "\n"
        # Add directions to result
        result = result + "  Directions: " + self.__directions + "\n"
        # Add duration to result
        result = result + "  Duration: " + self.__duration
        # Return the final result
        return result

class Prescription:
    """
    Represents a prescription given during a visit
    """
    
    def __init__(self, prescription_id, visit, doctor):
        """
        Initialize a prescription
        prescription_id: unique identifier for prescription
        visit: Visit object
        doctor: Doctor object who issued the prescription
        """
        # Private attribute for prescription ID
        self.__prescription_id = prescription_id
        # Private attribute for visit
        self.__visit = visit
        # Private attribute for doctor
        self.__doctor = doctor
        # Private attribute for medications list
        self.__medications = []
        # Private attribute for status (PENDING, SENT_TO_PHARMACY, DISPENSED)
        self.__status = "PENDING"
        # Private attribute for date issued
        self.__date_issued = ""
    
    # Getter for prescription ID
    def get_prescription_id(self):
        """Returns the prescription ID"""
        return self.__prescription_id
    
    # Getter for visit
    def get_visit(self):
        """Returns the visit"""
        return self.__visit
    
    # Getter for doctor
    def get_doctor(self):
        """Returns the doctor"""
        return self.__doctor
    
    # Method to add medication
    def add_medication(self, medication):
        """Adds a medication to the prescription"""
        # Append medication to medications list
        self.__medications.append(medication)
    
    # Getter for medications
    def get_medications(self):
        """Returns all medications"""
        return self.__medications
    
    # Getter for status
    def get_status(self):
        """Returns the prescription status"""
        return self.__status
    
    # Setter for status
    def set_status(self, status):
        """Sets the prescription status"""
        self.__status = status
    
    # Getter for date issued
    def get_date_issued(self):
        """Returns the date issued"""
        return self.__date_issued
    
    # Setter for date issued
    def set_date_issued(self, date_issued):
        """Sets the date issued"""
        self.__date_issued = date_issued
    
    # Method to send prescription to pharmacy
    def send_to_pharmacy(self):
        """Sends the prescription to pharmacy"""
        # Update status to sent to pharmacy
        self.__status = "SENT_TO_PHARMACY"
    
    # Method to mark as dispensed
    def mark_as_dispensed(self):
        """Marks the prescription as dispensed"""
        # Update status to dispensed
        self.__status = "DISPENSED"
    
    # String representation of prescription
    def __str__(self):
        """Returns string representation of prescription"""
        # Create result string
        result = "========== PRESCRIPTION ==========\n"
        # Add prescription ID to result
        result = result + "Prescription ID: " + str(self.__prescription_id) + "\n"
        # Add patient name to result
        result = result + "Patient: " + self.__visit.get_appointment().get_patient().get_name() + "\n"
        # Add doctor name to result
        result = result + "Doctor: " + self.__doctor.get_name() + "\n"
        # Add status to result
        result = result + "Status: " + self.__status + "\n"
        # Check if date issued exists
        if self.__date_issued:
            # Add date issued to result
            result = result + "Date Issued: " + self.__date_issued + "\n"
        # Add medications header
        result = result + "Medications:\n"
        # Loop through each medication
        for med in self.__medications:
            # Add medication details to result
            result = result + "  - " + med.get_drug_name() + " (" + med.get_dosage() + ")\n"
            # Add directions to result
            result = result + "    " + med.get_directions() + "\n"
            # Add duration to result
            result = result + "    Duration: " + med.get_duration() + "\n"
        # Add separator
        result = result + "=================================="
        # Return the final result
        return result
