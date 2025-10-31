"""
Laboratory Management Module
Contains LabOrder and LabResult classes
"""

class LabResult:
    """
    Represents the result of a laboratory test
    """
    
    def __init__(self, test_name, result_value, normal_range, notes=""):
        """
        Initialize a lab result
        test_name: name of the test
        result_value: the result value
        normal_range: normal range for this test
        notes: additional notes about the result
        """
        # Private attribute for test name
        self.__test_name = test_name
        # Private attribute for result value
        self.__result_value = result_value
        # Private attribute for normal range
        self.__normal_range = normal_range
        # Private attribute for notes
        self.__notes = notes
    
    # Getter for test name
    def get_test_name(self):
        """Returns the test name"""
        return self.__test_name
    
    # Getter for result value
    def get_result_value(self):
        """Returns the result value"""
        return self.__result_value
    
    # Getter for normal range
    def get_normal_range(self):
        """Returns the normal range"""
        return self.__normal_range
    
    # Getter for notes
    def get_notes(self):
        """Returns the notes"""
        return self.__notes
    
    # String representation of lab result
    def __str__(self):
        """Returns string representation of lab result"""
        # Create result string
        result = "  " + self.__test_name + ": " + str(self.__result_value) + "\n"
        # Add normal range to result
        result = result + "    Normal Range: " + self.__normal_range + "\n"
        # Check if notes exist
        if self.__notes:
            # Add notes to result
            result = result + "    Notes: " + self.__notes + "\n"
        # Return the final result
        return result

class LabOrder:
    """
    Represents a laboratory test order
    """
    
    def __init__(self, order_id, visit, doctor, test_name):
        """
        Initialize a lab order
        order_id: unique identifier for order
        visit: Visit object
        doctor: Doctor object who ordered the test
        test_name: name of the test ordered
        """
        # Private attribute for order ID
        self.__order_id = order_id
        # Private attribute for visit
        self.__visit = visit
        # Private attribute for doctor
        self.__doctor = doctor
        # Private attribute for test name
        self.__test_name = test_name
        # Private attribute for status (PENDING, IN_PROGRESS, COMPLETED)
        self.__status = "PENDING"
        # Private attribute for date ordered
        self.__date_ordered = ""
        # Private attribute for results list
        self.__results = []
    
    # Getter for order ID
    def get_order_id(self):
        """Returns the order ID"""
        return self.__order_id
    
    # Getter for visit
    def get_visit(self):
        """Returns the visit"""
        return self.__visit
    
    # Getter for doctor
    def get_doctor(self):
        """Returns the doctor"""
        return self.__doctor
    
    # Getter for test name
    def get_test_name(self):
        """Returns the test name"""
        return self.__test_name
    
    # Getter for status
    def get_status(self):
        """Returns the order status"""
        return self.__status
    
    # Setter for status
    def set_status(self, status):
        """Sets the order status"""
        self.__status = status
    
    # Getter for date ordered
    def get_date_ordered(self):
        """Returns the date ordered"""
        return self.__date_ordered
    
    # Setter for date ordered
    def set_date_ordered(self, date_ordered):
        """Sets the date ordered"""
        self.__date_ordered = date_ordered
    
    # Method to add result
    def add_result(self, lab_result):
        """Adds a result to the lab order"""
        # Append result to results list
        self.__results.append(lab_result)
        # Update status to completed
        self.__status = "COMPLETED"
    
    # Getter for results
    def get_results(self):
        """Returns all results"""
        return self.__results
    
    # Method to mark as in progress
    def mark_in_progress(self):
        """Marks the order as in progress"""
        # Update status to in progress
        self.__status = "IN_PROGRESS"
    
    # String representation of lab order
    def __str__(self):
        """Returns string representation of lab order"""
        # Create result string
        result = "========== LAB ORDER ==========\n"
        # Add order ID to result
        result = result + "Order ID: " + str(self.__order_id) + "\n"
        # Add patient name to result
        result = result + "Patient: " + self.__visit.get_appointment().get_patient().get_name() + "\n"
        # Add doctor name to result
        result = result + "Doctor: " + self.__doctor.get_name() + "\n"
        # Add test name to result
        result = result + "Test: " + self.__test_name + "\n"
        # Add status to result
        result = result + "Status: " + self.__status + "\n"
        # Check if date ordered exists
        if self.__date_ordered:
            # Add date ordered to result
            result = result + "Date Ordered: " + self.__date_ordered + "\n"
        # Check if results exist
        if self.__results:
            # Add results header
            result = result + "Results:\n"
            # Loop through each result
            for lab_result in self.__results:
                # Add result to output
                result = result + str(lab_result)
        # Add separator
        result = result + "==============================="
        # Return the final result
        return result
