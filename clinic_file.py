"""
Clinic Management Module
Contains Clinic and Department classes for managing clinic information
"""

class Department:
    """
    Represents a department within the clinic
    """
    
    def __init__(self, department_id, name, operating_hours):
        """
        Initialize a department
        department_id: unique identifier for department
        name: name of the department
        operating_hours: string describing operating hours
        """
        # Private attribute for department ID
        self.__department_id = department_id
        # Private attribute for department name
        self.__name = name
        # Private attribute for operating hours
        self.__operating_hours = operating_hours
    
    # Getter for department ID
    def get_department_id(self):
        """Returns the department ID"""
        return self.__department_id
    
    # Getter for department name
    def get_name(self):
        """Returns the department name"""
        return self.__name
    
    # Setter for department name
    def set_name(self, name):
        """Sets the department name"""
        self.__name = name
    
    # Getter for operating hours
    def get_operating_hours(self):
        """Returns the operating hours"""
        return self.__operating_hours
    
    # Setter for operating hours
    def set_operating_hours(self, operating_hours):
        """Sets the operating hours"""
        self.__operating_hours = operating_hours
    
    # String representation of department
    def __str__(self):
        """Returns string representation of department"""
        # Create result string
        result = "Department Information:\n"
        # Add department ID to result
        result = result + "ID: " + str(self.__department_id) + "\n"
        # Add name to result
        result = result + "Name: " + self.__name + "\n"
        # Add operating hours to result
        result = result + "Operating Hours: " + self.__operating_hours
        # Return the final result
        return result

class Clinic:
    """
    Represents the clinic with all its information and departments
    """
    
    def __init__(self, name, address, contact_numbers, email, website):
        """
        Initialize clinic with basic information
        name: clinic name
        address: clinic address
        contact_numbers: list of contact numbers
        email: clinic email
        website: clinic website
        """
        # Private attribute for clinic name
        self.__name = name
        # Private attribute for address
        self.__address = address
        # Private attribute for contact numbers
        self.__contact_numbers = contact_numbers
        # Private attribute for email
        self.__email = email
        # Private attribute for website
        self.__website = website
        # Private attribute for departments list
        self.__departments = []
    
    # Getter for clinic name
    def get_name(self):
        """Returns the clinic name"""
        return self.__name
    
    # Setter for clinic name
    def set_name(self, name):
        """Sets the clinic name"""
        self.__name = name
    
    # Getter for address
    def get_address(self):
        """Returns the clinic address"""
        return self.__address
    
    # Setter for address
    def set_address(self, address):
        """Sets the clinic address"""
        self.__address = address
    
    # Getter for contact numbers
    def get_contact_numbers(self):
        """Returns the contact numbers"""
        return self.__contact_numbers
    
    # Setter for contact numbers
    def set_contact_numbers(self, contact_numbers):
        """Sets the contact numbers"""
        self.__contact_numbers = contact_numbers
    
    # Getter for email
    def get_email(self):
        """Returns the clinic email"""
        return self.__email
    
    # Setter for email
    def set_email(self, email):
        """Sets the clinic email"""
        self.__email = email
    
    # Getter for website
    def get_website(self):
        """Returns the clinic website"""
        return self.__website
    
    # Setter for website
    def set_website(self, website):
        """Sets the clinic website"""
        self.__website = website
    
    # Method to add department
    def add_department(self, department):
        """Adds a department to the clinic"""
        # Append department to departments list
        self.__departments.append(department)
    
    # Method to get all departments
    def get_departments(self):
        """Returns all departments"""
        return self.__departments
    
    # Method to update clinic information
    def update_info(self, address=None, contact_numbers=None, email=None, website=None):
        """Updates clinic information"""
        # Update address if provided
        if address is not None:
            self.__address = address
        # Update contact numbers if provided
        if contact_numbers is not None:
            self.__contact_numbers = contact_numbers
        # Update email if provided
        if email is not None:
            self.__email = email
        # Update website if provided
        if website is not None:
            self.__website = website
    
    # String representation of clinic
    def __str__(self):
        """Returns string representation of clinic"""
        # Create result string
        result = "========== CLINIC INFORMATION ==========\n"
        # Add clinic name to result
        result = result + "Name: " + self.__name + "\n"
        # Add address to result
        result = result + "Address: " + self.__address + "\n"
        # Add contact numbers to result
        result = result + "Contact: " + ", ".join(self.__contact_numbers) + "\n"
        # Add email to result
        result = result + "Email: " + self.__email + "\n"
        # Add website to result
        result = result + "Website: " + self.__website + "\n"
        # Add departments header
        result = result + "Departments:\n"
        # Loop through each department
        for dept in self.__departments:
            # Add department name to result
            result = result + "  - " + dept.get_name() + "\n"
        # Add separator
        result = result + "========================================"
        # Return the final result
        return result
