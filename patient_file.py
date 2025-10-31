"""
Patient Management Module
Contains Patient class for managing patient information
Patient class inherits from Person base class (INHERITANCE)
"""

# Import Person base class
from person_file import Person

class Patient(Person):
    """
    Represents a patient in the clinic system
    Inherits from Person base class
    """
    
    def __init__(self, patient_id, name, date_of_birth, contact, address):
        """
        Initialize a patient
        patient_id: unique identifier for patient
        name: patient name
        date_of_birth: patient date of birth
        contact: patient contact number
        address: patient address
        """
        # Call parent class constructor using super()
        super().__init__(patient_id, name, contact)
        
        # Private attribute for date of birth (specific to Patient)
        self.__date_of_birth = date_of_birth
        # Private attribute for address (specific to Patient)
        self.__address = address
        # Private attribute for emergency contact
        self.__emergency_contact = None
        # Private attribute for insurance details
        self.__insurance = None
        # Private attribute for allergies list
        self.__allergies = []
        # Private attribute for medical history summary
        self.__medical_history = ""
        # Private attribute for upcoming appointments
        self.__appointments = []
        # Private attribute for medical record reference
        self.__medical_record = None
    
    # Getter for patient ID (inherited from Person)
    def get_patient_id(self):
        """Returns the patient ID"""
        # Use inherited method from Person class
        return self.get_person_id()
    
    # Getter for date of birth
    def get_date_of_birth(self):
        """Returns the date of birth"""
        return self.__date_of_birth
    
    # Setter for date of birth
    def set_date_of_birth(self, date_of_birth):
        """Sets the date of birth"""
        self.__date_of_birth = date_of_birth
    
    # Getter for address
    def get_address(self):
        """Returns the address"""
        return self.__address
    
    # Setter for address
    def set_address(self, address):
        """Sets the address"""
        self.__address = address
    
    # Getter for emergency contact
    def get_emergency_contact(self):
        """Returns the emergency contact"""
        return self.__emergency_contact
    
    # Setter for emergency contact
    def set_emergency_contact(self, emergency_contact):
        """Sets the emergency contact"""
        self.__emergency_contact = emergency_contact
    
    # Getter for insurance
    def get_insurance(self):
        """Returns the insurance details"""
        return self.__insurance
    
    # Setter for insurance
    def set_insurance(self, insurance):
        """Sets the insurance details"""
        self.__insurance = insurance
    
    # Getter for allergies
    def get_allergies(self):
        """Returns the list of allergies"""
        return self.__allergies
    
    # Method to add allergy
    def add_allergy(self, allergy):
        """Adds an allergy to the patient's record"""
        # Append allergy to allergies list
        self.__allergies.append(allergy)
    
    # Getter for medical history
    def get_medical_history(self):
        """Returns the medical history"""
        return self.__medical_history
    
    # Setter for medical history
    def set_medical_history(self, medical_history):
        """Sets the medical history"""
        self.__medical_history = medical_history
    
    # Method to add appointment
    def add_appointment(self, appointment):
        """Adds an appointment to patient's list"""
        # Append appointment to appointments list
        self.__appointments.append(appointment)
    
    # Method to get all appointments
    def get_appointments(self):
        """Returns all appointments"""
        return self.__appointments
    
    # Setter for medical record
    def set_medical_record(self, medical_record):
        """Sets the medical record reference"""
        self.__medical_record = medical_record
    
    # Getter for medical record
    def get_medical_record(self):
        """Returns the medical record"""
        return self.__medical_record
    
    # Method to download visit summaries
    def download_visit_summary(self):
        """Downloads visit summaries for the patient"""
        # Print download message header
        print("\n" + "============================================================")
        print("DOWNLOADING VISIT SUMMARIES")
        print("============================================================")
        
        # Check if medical record exists
        if self.__medical_record is None:
            # Print error message if no medical record
            print("No medical record found for this patient.")
            print("Download failed!")
            print("============================================================")
            return
        
        # Get all visits from medical record
        visits = self.__medical_record.get_visits()
        
        # Check if visits exist
        if len(visits) == 0:
            # Print message if no visits
            print("No visits found to download.")
            print("Download failed!")
            print("============================================================")
            return
        
        # Print download in progress message
        print("Downloading " + str(len(visits)) + " visit summaries")
        print("\n")
        
        # Loop through each visit
        for i in range(len(visits)):
            # Get visit
            visit = visits[i]
            # Print visit number
            print("--- VISIT " + str(i + 1) + " ---")
            # Print visit details
            print(visit)
            print("\n")
        
        # Print success message
        print("============================================================")
        print("DOWNLOAD COMPLETE!")
        print("Total visits downloaded: " + str(len(visits)))
        print("File saved as: patient_" + str(self.get_patient_id()) + "_visits.pdf")
        print("============================================================")
    
    # Method to update patient profile
    def update_profile(self, contact=None, address=None, emergency_contact=None):
        """Updates patient profile information"""
        # Update contact if provided (uses parent class setter)
        if contact is not None:
            self.set_contact(contact)
        # Update address if provided
        if address is not None:
            self.__address = address
        # Update emergency contact if provided
        if emergency_contact is not None:
            self.__emergency_contact = emergency_contact
    
    # Override parent class __str__ method (POLYMORPHISM)
    def __str__(self):
        """Returns string representation of patient"""
        # Create result string
        result = "========== PATIENT PROFILE ==========\n"
        # Add patient ID to result
        result = result + "Patient ID: " + str(self.get_patient_id()) + "\n"
        # Add name to result (inherited from Person)
        result = result + "Name: " + self.get_name() + "\n"
        # Add date of birth to result
        result = result + "Date of Birth: " + self.__date_of_birth + "\n"
        # Add contact to result (inherited from Person)
        result = result + "Contact: " + self.get_contact() + "\n"
        # Add address to result
        result = result + "Address: " + self.__address + "\n"
        # Check if emergency contact exists
        if self.__emergency_contact:
            # Add emergency contact to result
            result = result + "Emergency Contact: " + self.__emergency_contact + "\n"
        # Check if insurance exists
        if self.__insurance:
            # Add insurance info to result
            result = result + "Insurance: " + str(self.__insurance) + "\n"
        # Check if allergies exist
        if self.__allergies:
            # Add allergies to result
            result = result + "Allergies: " + ", ".join(self.__allergies) + "\n"
        # Check if medical history exists
        if self.__medical_history:
            # Add medical history to result
            result = result + "Medical History: " + self.__medical_history + "\n"
        # Add separator
        result = result + "====================================="
        # Return the final result
        return result