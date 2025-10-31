"""
Billing and Insurance Management Module
Contains Insurance, Invoice, and Payment classes
"""

class Insurance:
    """
    Represents patient insurance information
    """
    
    def __init__(self, insurance_id, provider_name, policy_number, coverage_percentage):
        """
        Initialize insurance
        insurance_id: unique identifier for insurance
        provider_name: name of insurance provider
        policy_number: insurance policy number
        coverage_percentage: percentage of coverage (e.g., 80 for 80%)
        """
        # Private attribute for insurance ID
        self.__insurance_id = insurance_id
        # Private attribute for provider name
        self.__provider_name = provider_name
        # Private attribute for policy number
        self.__policy_number = policy_number
        # Private attribute for coverage percentage
        self.__coverage_percentage = coverage_percentage
    
    # Getter for insurance ID
    def get_insurance_id(self):
        """Returns the insurance ID"""
        return self.__insurance_id
    
    # Getter for provider name
    def get_provider_name(self):
        """Returns the provider name"""
        return self.__provider_name
    
    # Getter for policy number
    def get_policy_number(self):
        """Returns the policy number"""
        return self.__policy_number
    
    # Getter for coverage percentage
    def get_coverage_percentage(self):
        """Returns the coverage percentage"""
        return self.__coverage_percentage
    
    # Method to calculate coverage amount
    def calculate_coverage(self, total_amount):
        """Calculates the insurance coverage amount"""
        # Calculate coverage amount
        coverage = (total_amount * self.__coverage_percentage) / 100.0
        # Return coverage amount
        return coverage
    
    # String representation of insurance
    def __str__(self):
        """Returns string representation of insurance"""
        # Create result string
        result = "Insurance: " + self.__provider_name + "\n"
        # Add policy number to result
        result = result + "Policy: " + self.__policy_number + "\n"
        # Add coverage percentage to result
        result = result + "Coverage: " + str(self.__coverage_percentage) + "%"
        # Return the final result
        return result

class Payment:
    """
    Represents a payment transaction
    """
    
    def __init__(self, payment_id, amount, payment_method, payment_date):
        """
        Initialize a payment
        payment_id: unique identifier for payment
        amount: payment amount
        payment_method: method of payment (CARD, WALLET, INSURANCE)
        payment_date: date of payment
        """
        # Private attribute for payment ID
        self.__payment_id = payment_id
        # Private attribute for amount
        self.__amount = amount
        # Private attribute for payment method
        self.__payment_method = payment_method
        # Private attribute for payment date
        self.__payment_date = payment_date
        # Private attribute for status (PENDING, COMPLETED, FAILED)
        self.__status = "PENDING"
    
    # Getter for payment ID
    def get_payment_id(self):
        """Returns the payment ID"""
        return self.__payment_id
    
    # Getter for amount
    def get_amount(self):
        """Returns the payment amount"""
        return self.__amount
    
    # Getter for payment method
    def get_payment_method(self):
        """Returns the payment method"""
        return self.__payment_method
    
    # Getter for payment date
    def get_payment_date(self):
        """Returns the payment date"""
        return self.__payment_date
    
    # Getter for status
    def get_status(self):
        """Returns the payment status"""
        return self.__status
    
    # Method to process payment
    def process_payment(self):
        """Processes the payment"""
        # Update status to completed
        self.__status = "COMPLETED"
    
    # Method to fail payment
    def fail_payment(self):
        """Marks the payment as failed"""
        # Update status to failed
        self.__status = "FAILED"
    
    # String representation of payment
    def __str__(self):
        """Returns string representation of payment"""
        # Create result string
        result = "Payment ID: " + str(self.__payment_id) + "\n"
        # Add amount to result
        result = result + "Amount: $" + str(self.__amount) + "\n"
        # Add payment method to result
        result = result + "Method: " + self.__payment_method + "\n"
        # Add date to result
        result = result + "Date: " + self.__payment_date + "\n"
        # Add status to result
        result = result + "Status: " + self.__status
        # Return the final result
        return result

class Invoice:
    """
    Represents an invoice for a visit
    """
    
    def __init__(self, invoice_id, visit):
        """
        Initialize an invoice
        invoice_id: unique identifier for invoice
        visit: Visit object
        """
        # Private attribute for invoice ID
        self.__invoice_id = invoice_id
        # Private attribute for visit
        self.__visit = visit
        # Private attribute for consultation fee
        self.__consultation_fee = 0.0
        # Private attribute for lab charges
        self.__lab_charges = 0.0
        # Private attribute for medication_charges
        self.__medication_charges = 0.0
        # Private attribute for other charges
        self.__other_charges = 0.0
        # Private attribute for subtotal
        self.__subtotal = 0.0
        # Private attribute for insurance coverage
        self.__insurance_coverage = 0.0
        # Private attribute for patient copay
        self.__patient_copay = 0.0
        # Private attribute for payment
        self.__payment = None
        # Private attribute for status (PENDING, PAID, CANCELLED)
        self.__status = "PENDING"
    
    # Getter for invoice ID
    def get_invoice_id(self):
        """Returns the invoice ID"""
        return self.__invoice_id
    
    # Getter for visit
    def get_visit(self):
        """Returns the visit"""
        return self.__visit
    
    # Setter for consultation fee
    def set_consultation_fee(self, fee):
        """Sets the consultation fee"""
        self.__consultation_fee = fee
        # Recalculate totals
        self.__calculate_totals()
    
    # Setter for lab charges
    def set_lab_charges(self, charges):
        """Sets the lab charges"""
        self.__lab_charges = charges
        # Recalculate totals
        self.__calculate_totals()
    
    # Setter for medication charges
    def set_medication_charges(self, charges):
        """Sets the medication charges"""
        self.__medication_charges = charges
        # Recalculate totals
        self.__calculate_totals()
    
    # Setter for other charges
    def set_other_charges(self, charges):
        """Sets the other charges"""
        self.__other_charges = charges
        # Recalculate totals
        self.__calculate_totals()
    
    # Private method to calculate totals
    def __calculate_totals(self):
        """Calculates the invoice totals"""
        # Calculate subtotal
        self.__subtotal = self.__consultation_fee + self.__lab_charges + self.__medication_charges + self.__other_charges
        # Get patient from visit
        patient = self.__visit.get_appointment().get_patient()
        # Get patient insurance
        insurance = patient.get_insurance()
        # Check if patient has insurance
        if insurance:
            # Calculate insurance coverage
            self.__insurance_coverage = insurance.calculate_coverage(self.__subtotal)
            # Calculate patient copay
            self.__patient_copay = self.__subtotal - self.__insurance_coverage
        else:
            # No insurance coverage
            self.__insurance_coverage = 0.0
            # Patient pays full amount
            self.__patient_copay = self.__subtotal
    
    # Method to apply insurance
    def apply_insurance(self):
        """Applies insurance coverage to the invoice"""
        # Recalculate totals with insurance
        self.__calculate_totals()
    
    # Getter for subtotal
    def get_subtotal(self):
        """Returns the subtotal"""
        return self.__subtotal
    
    # Getter for insurance coverage
    def get_insurance_coverage(self):
        """Returns the insurance coverage amount"""
        return self.__insurance_coverage
    
    # Getter for patient copay
    def get_patient_copay(self):
        """Returns the patient copay amount"""
        return self.__patient_copay
    
    # Method to add payment
    def add_payment(self, payment):
        """Adds a payment to the invoice"""
        # Set payment
        self.__payment = payment
        # Process the payment
        payment.process_payment()
        # Update status to paid
        self.__status = "PAID"
    
    # Getter for payment
    def get_payment(self):
        """Returns the payment"""
        return self.__payment
    
    # Getter for status
    def get_status(self):
        """Returns the invoice status"""
        return self.__status
    
    # String representation of invoice
    def __str__(self):
        """Returns string representation of invoice"""
        # Create result string
        result = "========== INVOICE ==========\n"
        # Add invoice ID to result
        result = result + "Invoice ID: " + str(self.__invoice_id) + "\n"
        # Add patient name to result
        result = result + "Patient: " + self.__visit.get_appointment().get_patient().get_name() + "\n"
        # Add date to result
        result = result + "Date: " + self.__visit.get_appointment().get_date() + "\n"
        # Add separator
        result = result + "-----------------------------\n"
        # Add consultation fee to result
        result = result + "Consultation Fee:    $" + str(self.__consultation_fee) + "\n"
        # Add lab charges to result
        result = result + "Lab Charges:         $" + str(self.__lab_charges) + "\n"
        # Add medication charges to result
        result = result + "Medication Charges:  $" + str(self.__medication_charges) + "\n"
        # Add other charges to result
        result = result + "Other Charges:       $" + str(self.__other_charges) + "\n"
        # Add separator
        result = result + "-----------------------------\n"
        # Add subtotal to result
        result = result + "Subtotal:            $" + str(self.__subtotal) + "\n"
        # Add insurance coverage to result
        result = result + "Insurance Coverage: -$" + str(self.__insurance_coverage) + "\n"
        # Add separator
        result = result + "-----------------------------\n"
        # Add patient copay to result
        result = result + "Patient Copay:       $" + str(self.__patient_copay) + "\n"
        # Add status to result
        result = result + "Status: " + self.__status + "\n"
        # Add separator
        result = result + "============================="
        # Return the final result
        return result
