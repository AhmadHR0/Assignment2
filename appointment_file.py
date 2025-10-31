"""
Appointment Management Module
Contains Appointment class for managing appointments
"""

class Appointment:
    """
    Represents an appointment between a patient and doctor
    """
    
    def __init__(self, appointment_id, patient, doctor, date, time, duration):
        """
        Initialize an appointment
        appointment_id: unique identifier for appointment
        patient: Patient object
        doctor: Doctor object
        date: appointment date
        time: appointment time
        duration: appointment duration in minutes
        """
        # Private attribute for appointment ID
        self.__appointment_id = appointment_id
        # Private attribute for patient
        self.__patient = patient
        # Private attribute for doctor
        self.__doctor = doctor
        # Private attribute for date
        self.__date = date
        # Private attribute for time
        self.__time = time
        # Private attribute for duration
        self.__duration = duration
        # Private attribute for status (SCHEDULED, COMPLETED, CANCELLED)
        self.__status = "SCHEDULED"
        # Private attribute for notes
        self.__notes = ""
    
    # Getter for appointment ID
    def get_appointment_id(self):
        """Returns the appointment ID"""
        return self.__appointment_id
    
    # Getter for patient
    def get_patient(self):
        """Returns the patient"""
        return self.__patient
    
    # Getter for doctor
    def get_doctor(self):
        """Returns the doctor"""
        return self.__doctor
    
    # Getter for date
    def get_date(self):
        """Returns the appointment date"""
        return self.__date
    
    # Setter for date
    def set_date(self, date):
        """Sets the appointment date"""
        self.__date = date
    
    # Getter for time
    def get_time(self):
        """Returns the appointment time"""
        return self.__time
    
    # Setter for time
    def set_time(self, time):
        """Sets the appointment time"""
        self.__time = time
    
    # Getter for duration
    def get_duration(self):
        """Returns the appointment duration"""
        return self.__duration
    
    # Setter for duration
    def set_duration(self, duration):
        """Sets the appointment duration"""
        self.__duration = duration
    
    # Getter for status
    def get_status(self):
        """Returns the appointment status"""
        return self.__status
    
    # Setter for status
    def set_status(self, status):
        """Sets the appointment status"""
        self.__status = status
    
    # Getter for notes
    def get_notes(self):
        """Returns the appointment notes"""
        return self.__notes
    
    # Setter for notes
    def set_notes(self, notes):
        """Sets the appointment notes"""
        self.__notes = notes
    
    # Method to reschedule appointment
    def reschedule(self, new_date, new_time):
        """Reschedules the appointment to a new date and time"""
        # Update date to new date
        self.__date = new_date
        # Update time to new time
        self.__time = new_time
        # Update status to rescheduled
        self.__status = "RESCHEDULED"
    
    # Method to cancel appointment
    def cancel(self):
        """Cancels the appointment"""
        # Update status to cancelled
        self.__status = "CANCELLED"
    
    # Method to complete appointment
    def complete(self):
        """Marks the appointment as completed"""
        # Update status to completed
        self.__status = "COMPLETED"
    
    # Method to search available slots with filters
    @staticmethod
    def search_available_slots(doctors, date, doctor_id=None, specialty=None):
        """
        Searches for available appointment slots with optional filters
        doctors: list of Doctor objects
        date: date to search for
        doctor_id: optional filter by specific doctor ID
        specialty: optional filter by doctor specialty
        Returns list of available slots
        """
        # Create empty list for available slots
        available_slots = []
        # Define time slots for a day
        time_slots = ["09:00", "09:30", "10:00", "10:30", "11:00", "11:30", 
                      "14:00", "14:30", "15:00", "15:30", "16:00", "16:30"]
        # Loop through each doctor
        for doctor in doctors:
            # Check if filtering by doctor ID
            if doctor_id is not None:
                # Skip if this doctor ID does not match
                if doctor.get_doctor_id() != doctor_id:
                    continue
            # Check if filtering by specialty
            if specialty is not None:
                # Skip if this doctor specialty does not match
                if doctor.get_specialty() != specialty:
                    continue
            # Loop through each time slot
            for time_slot in time_slots:
                # Check if doctor is available at this time
                if doctor.is_available_on_date(date, time_slot):
                    # Create slot info
                    slot_info = {
                        "doctor": doctor,
                        "date": date,
                        "time": time_slot
                    }
                    # Add slot to available slots
                    available_slots.append(slot_info)
        # Return available slots
        return available_slots
    
    # String representation of appointment
    def __str__(self):
        """Returns string representation of appointment"""
        # Create result string
        result = "========== APPOINTMENT DETAILS ==========\n"
        # Add appointment ID to result
        result = result + "Appointment ID: " + str(self.__appointment_id) + "\n"
        # Add patient name to result
        result = result + "Patient: " + self.__patient.get_name() + "\n"
        # Add doctor name to result
        result = result + "Doctor: " + self.__doctor.get_name() + "\n"
        # Add specialty to result
        result = result + "Specialty: " + self.__doctor.get_specialty() + "\n"
        # Add date to result
        result = result + "Date: " + self.__date + "\n"
        # Add time to result
        result = result + "Time: " + self.__time + "\n"
        # Add duration to result
        result = result + "Duration: " + str(self.__duration) + " minutes\n"
        # Add status to result
        result = result + "Status: " + self.__status + "\n"
        # Check if notes exist
        if self.__notes:
            # Add notes to result
            result = result + "Notes: " + self.__notes + "\n"
        # Add separator
        result = result + "========================================="
        # Return the final result
        return result