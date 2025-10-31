"""
Staff Management Module
Contains Staff class for managing clinic staff with roles
Staff class inherits from Person base class (INHERITANCE)
"""

# Import Person base class
from person_file import Person

class Staff(Person):
    """
    Represents a staff member in the clinic system with specific roles
    Inherits from Person base class
    """
    
    def __init__(self, staff_id, name, role, department, contact):
        """
        Initialize a staff member
        staff_id: unique identifier for staff
        name: staff member name
        role: staff role (NURSE, RECEPTIONIST, LAB_TECHNICIAN, PHARMACIST, ADMIN)
        department: department where staff works
        contact: staff contact number
        """
        # Call parent class constructor using super()
        super().__init__(staff_id, name, contact)
        
        # Private attribute for staff role (specific to Staff)
        self.__role = role
        # Private attribute for department (specific to Staff)
        self.__department = department
        # Private attribute for working hours
        self.__working_hours = {}
        # Private attribute for availability status
        self.__is_available = True
        # Private attribute for assigned tasks
        self.__assigned_tasks = []
    
    # Getter for staff ID (inherited from Person)
    def get_staff_id(self):
        """Returns the staff ID"""
        # Use inherited method from Person class
        return self.get_person_id()
    
    # Getter for role
    def get_role(self):
        """Returns the staff role"""
        return self.__role
    
    # Setter for role
    def set_role(self, role):
        """Sets the staff role"""
        self.__role = role
    
    # Getter for department
    def get_department(self):
        """Returns the department"""
        return self.__department
    
    # Setter for department
    def set_department(self, department):
        """Sets the department"""
        self.__department = department
    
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
    
    # Method to add task
    def add_task(self, task):
        """Adds a task to staff member's list"""
        # Append task to assigned tasks list
        self.__assigned_tasks.append(task)
    
    # Method to get all tasks
    def get_assigned_tasks(self):
        """Returns all assigned tasks"""
        return self.__assigned_tasks
    
    # Method to check if staff has specific role
    def has_role(self, role):
        """Checks if staff member has a specific role"""
        # Compare staff role with given role
        return self.__role == role
    
    # Method to check if staff can access EMR
    def can_access_emr(self):
        """Checks if staff can access Electronic Medical Records"""
        # Define roles that can access EMR
        allowed_roles = ["NURSE", "LAB_TECHNICIAN", "ADMIN"]
        # Check if staff role is in allowed roles
        return self.__role in allowed_roles
    
    # Override parent class __str__ method (POLYMORPHISM)
    def __str__(self):
        """Returns string representation of staff"""
        # Create result string
        result = "========== STAFF PROFILE ==========\n"
        # Add staff ID to result
        result = result + "Staff ID: " + str(self.get_staff_id()) + "\n"
        # Add name to result (inherited from Person)
        result = result + "Name: " + self.get_name() + "\n"
        # Add role to result
        result = result + "Role: " + self.__role + "\n"
        # Add department to result
        result = result + "Department: " + self.__department + "\n"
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
        # Check if tasks exist
        if self.__assigned_tasks:
            # Add tasks count to result
            result = result + "Assigned Tasks: " + str(len(self.__assigned_tasks)) + "\n"
        # Add separator
        result = result + "==================================="
        # Return the final result
        return result