"""
Person Base Class Module
Contains Person class as base class for Patient, Doctor, and Staff
This demonstrates INHERITANCE in Object-Oriented Programming
"""

class Person:
    """
    Base class representing a person in the clinic system
    This class will be inherited by Patient, Doctor, and Staff classes
    """
    
    def __init__(self, person_id, name, contact):
        """
        Initialize a person with basic information
        person_id: unique identifier for person
        name: person's full name
        contact: person's contact number
        """
        # Private attribute for person ID
        self.__person_id = person_id
        # Private attribute for name
        self.__name = name
        # Private attribute for contact number
        self.__contact = contact
    
    # Getter for person ID
    def get_person_id(self):
        """Returns the person ID"""
        return self.__person_id
    
    # Getter for name
    def get_name(self):
        """Returns the person name"""
        return self.__name
    
    # Setter for name
    def set_name(self, name):
        """Sets the person name"""
        self.__name = name
    
    # Getter for contact
    def get_contact(self):
        """Returns the contact number"""
        return self.__contact
    
    # Setter for contact
    def set_contact(self, contact):
        """Sets the contact number"""
        self.__contact = contact
    
    # Method to display basic info (can be overridden by child classes)
    def display_basic_info(self):
        """Displays basic person information"""
        # Create info string
        info = "ID: " + str(self.__person_id) + "\n"
        # Add name to info
        info = info + "Name: " + self.__name + "\n"
        # Add contact to info
        info = info + "Contact: " + self.__contact
        # Return the info
        return info
    
    # String representation of person
    def __str__(self):
        """Returns string representation of person"""
        # Return basic info
        return self.display_basic_info()