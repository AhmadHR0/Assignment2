"""
Doctor Management Module
Contains Doctor class for managing doctor information
Doctor class inherits from Person base class (INHERITANCE)
"""

# Import Person base class
from person_file import Person

class Doctor(Person):
    """
    Represents a doctor in the clinic system
    Inherits from Person base class
    """
    
    def __init__(self, doctor_id, name, specialty, qualifications, contact):
        """
        Initialize a doctor
        doctor_id: unique identifier for doctor
        name: doctor name
        specialty: doctor's specialty
        qualifications: doctor's qualifications
        contact: doctor's contact number
        """
        # Call parent class constructor using super()
        super().__init__(doctor_id, name, contact)
        
        # Private attribute for specialty (specific to Doctor)
        self.__specialty = specialty
        # Private attribute for qualifications (specific to Doctor)
        self.__qualifications = qualifications
        # Private attribute for working hours
        self.__working_hours = {}
        # Private attribute for availability status
        self.__is_available = True
        # Private attribute for appointments list
        self.__appointments = []
    
    # Getter for doctor ID (inherited from Person)
    def get_doctor_id(self):
        """Returns the doctor ID"""
        # Use inherited method from Person class
        return self.get_person_id()
    
    # Getter for specialty
    def get_specialty(self):
        """Returns the specialty"""
        return self.__specialty
    
    # Setter for specialty
    def set_specialty(self, specialty):
        """Sets the specialty"""
        self.__specialty = specialty
    
    # Getter for qualifications
    def get_qualifications(self):
        """Returns the qualifications"""
        return self.__qualifications
    
    # Setter for qualifications
    def set_qualifications(self, qualifications):
        """Sets the qualifications"""
        self.__qualifications = qualifications
    
    # Getter for working hours
    def get_working_hours(self):
        """Returns the working hours"""
        return self.__working_hours
    
    # Method to set working hours for a day
    def set_working_hours(self, day, hours):
        """Sets working hours for a specific day"""
        # Add day and hours to working hours dictionary
        self.__working_hours[day] = hours
    
    # Getter for availability status
    def get_is_available(self):
        """Returns the availability status"""
        return self.__is_available
    
    # Setter for availability status
    def set_is_available(self, is_available):
        """Sets the availability status"""
        self.__is_available = is_available
    
    # Method to add appointment
    def add_appointment(self, appointment):
        """Adds an appointment to doctor's schedule"""
        # Append appointment to appointments list
        self.__appointments.append(appointment)
    
    # Method to get all appointments
    def get_appointments(self):
        """Returns all appointments"""
        return self.__appointments
    
    # Method to check if doctor is available on a date
    def is_available_on_date(self, date, time):
        """Checks if doctor is available on specific date and time"""
        # Check if doctor is generally available
        if not self.__is_available:
            # Return False if not available
            return False
        # Loop through all appointments
        for appointment in self.__appointments:
            # Get appointment date
            appt_date = appointment.get_date()
            # Get appointment time
            appt_time = appointment.get_time()
            # Check if appointment is on same date and time
            if appt_date == date and appt_time == time:
                # Return False if slot is taken
                return False
        # Return True if available
        return True
    
    # Override parent class __str__ method (POLYMORPHISM)
    def __str__(self):
        """Returns string representation of doctor"""
        # Create result string
        result = "========== DOCTOR PROFILE ==========\n"
        # Add doctor ID to result
        result = result + "Doctor ID: " + str(self.get_doctor_id()) + "\n"
        # Add name to result (inherited from Person)
        result = result + "Name: " + self.get_name() + "\n"
        # Add specialty to result
        result = result + "Specialty: " + self.__specialty + "\n"
        # Add qualifications to result
        result = result + "Qualifications: " + self.__qualifications + "\n"
        # Add contact to result (inherited from Person)
        result = result + "Contact: " + self.get_contact() + "\n"
        # Add availability status to result
        result = result + "Available: " + str(self.__is_available) + "\n"
        # Check if working hours exist
        if self.__working_hours:
            # Add working hours header
            result = result + "Working Hours:\n"
            # Loop through each day in working hours
            for day, hours in self.__working_hours.items():
                # Add day and hours to result
                result = result + "  " + day + ": " + hours + "\n"
        # Add separator
        result = result + "===================================="
        # Return the final result
        return result