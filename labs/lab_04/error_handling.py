# CODE PURPOSE: Observe what happens when python encounters an exception

# Store the first number
FIRST_NUMBER = 10

# Store the second number
SECOND_NUMBER = 0

# Attempt to divide the first number by the second number
# RESULT = FIRST_NUMBER / SECOND_NUMBER

# Print the result of the division
# print("The result of the division is:", RESULT)

# print("Program execution completed")

# CODE PURPOSE: Observe a different exception caused by accessing a missing key in a dictionary

# Create a dictionary with some key-value pairs
device = {
    "name": "Router",
    "online": True
}

# Attempt to access a key that does not exist in the dictionary
# print(device["ip_address"])

# CODE PURPOSE: Observe a TypeError caused by an incompatible operation between different data types

# Store a number
AGE = 26

# Store text
NAME = "John"

# Attempt to add a number and a string
# result = AGE + NAME

# Display the result
# print(result)

# CODE PURPOSE: Demonstrate how try and except handle a ZeroDivisionError

# Store the first number
FIRST_NUM = 10

# Store the second number
SECOND_NUM = 0

# Begin a block containing code that might raise an exception
# try:

# result = FIRST_NUM / SECOND_NUM

# print("The result of the division is:", result)

# except ZeroDivisionError:

# print("Error: Division by zero is not allowed")

# print("Program execution completed.")


# CODE PURPOSE: Demontsrate what happens when an except block specifies the wrong exception type

NUM_1 = 10
NUM_2 = 0

# try:
# div = NUM_1 / NUM_2

# print("Result: ", div)

# except TypeError:
# print("A type error occured.")

# print("Program execution completed.")

# CODE PURPOSE: Demonstrate handling multiple exception types using separate except blocks.

# Store a numerical value.
number = 10

# Store a divisor that will cause a division error.
divisor = 0

# Begin a block containing code that might raise exceptions.
# try:

# Attempt to divide the number by the divisor.
# reslt = number / divisor

# Display the result.
# print("Result:", reslt)

# Catch a ZeroDivisionError.
# except ZeroDivisionError:

# Display a message explaining the division error.
# print("Error: Cannot divide by zero.")

# Catch a TypeError.
# except TypeError:

# Display a message explaining the type error.
# print("Error: Incompatible data types.")

# print("Program execution completed.")


# CODE PURPOSE: Demonstrate catching multiple exception types using one except block.

# Store the first number.
num = 10

# Store a divisor that will cause an exception.
divi = 0

# Begin a block containing code that might raise exceptions.
try:

    # Attempt to divide the number by the divisor.
    resulto = num / divi

    # Display the result.
    print("Result:", resulto)

# Catch either a ZeroDivisionError or a TypeError.
except (ZeroDivisionError, TypeError):

    # Display a general error message.
    print("The operation could not be completed.")

# Display a message after the exception handling block.
print("Program execution completed.")


# CODE PURPOSE: Demonstrate capturing and displaying exception information.

# Store the first number.
n = 10

# Store a divisor that will cause an exception.
d = 0

# Begin a block containing code that might raise an exception.
try:

    # Attempt to divide the number by the divisor.
    r = n / d

    # Display the result.
    print("Result:", r)

# Catch a ZeroDivisionError and assign its exception object to error.
except ZeroDivisionError as error:

    # Display the exception type.
    print("Exception type:", type(error).__name__)

    # Display the exception message.
    print("Exception message:", error)

# Display a message after the exception handling block.
print("Program execution completed.")


# CODE PURPOSE: Demonstrate how the else clause executes when no exception occurs.

# Store the first number.
number_20 = 20

# Store a divisor that will allow successful division.
divisor_4 = 4

# Begin a block containing code that might raise an exception.
try:

    # Attempt to divide the number by the divisor.
    result_div = number_20 / divisor_4

# Catch a ZeroDivisionError if the division fails.
except ZeroDivisionError:

    # Display an error message.
    print("Error: Cannot divide by zero.")

# Execute this block only if the try block succeeds.
else:

    # Display the successful division result.
    print("Division successful. Result:", result_div)

# Display a message after the exception handling structure.
print("Program execution completed.")


# CODE PURPOSE: Demonstrate that the else clause is skipped when an exception occurs.

# Store the value to be divided.
calculation_value = 20

# Store a divisor that will cause an exception.
calculation_divisor = 0

# Begin a block containing code that might raise an exception.
try:

    # Attempt to divide the calculation value by its divisor.
    calculation_result = calculation_value / calculation_divisor

# Catch a ZeroDivisionError if the division fails.
except ZeroDivisionError:

    # Display an error message.
    print("Error: Cannot divide by zero.")

# Execute this block only if the try block succeeds.
else:

    # Display the successful calculation result.
    print("Division successful. Result:", calculation_result)

# Display a message after the exception handling structure.
print("Program execution completed.")


# CODE PURPOSE: Demonstrate that finally executes whether an exception occurs or not.

# Store the first calculation value.
division_input = 30

# Store a divisor that causes an exception.
division_factor = 0

# Begin a block containing code that might raise an exception.
try:

    # Attempt the division.
    division_output = division_input / division_factor

    # Display the calculation result if successful.
    print("Result:", division_output)

# Catch a ZeroDivisionError if the division fails.
except ZeroDivisionError:

    # Display an error message.
    print("Error: Division by zero is not allowed.")

# Execute this block regardless of whether an exception occurred.
finally:

    # Display a message confirming the final block executed.
    print("The finally block has executed.")

# Display a message after the exception handling structure.
print("Program execution completed.")


# CODE PURPOSE: Demonstrate how to deliberately raise an exception using raise.

# Store a deliberately invalid age.
# customer_age = -5

# Check whether the age violates our defined rule.
# if customer_age < 0:

# Raise a ValueError because the supplied age is invalid.
# raise ValueError("Age cannot be negative.")

# Display the age if it passes validation.
# print("Customer age:", customer_age)

# Display a completion message.
# print("Age validation completed.")


# CODE PURPOSE: Demonstrate raising and handling a ValueError within the same program.

# Store an invalid network port number.
network_port = 70000

# Begin a block containing code that might raise an exception.
try:

    # Check whether the port number is outside the valid TCP/UDP port range.
    if network_port < 0 or network_port > 65535:

        # Raise a ValueError when the port number is invalid.
        raise ValueError("Port number must be between 0 and 65535.")

    # Display the port number if validation succeeds.
    print("Valid network port:", network_port)

# Catch the deliberately raised ValueError.
except ValueError as error:

    # Display the exception message.
    print("Validation error:", error)

# Display a message after the exception handling structure.
print("Port validation completed.")


# CODE PURPOSE: Demonstrate catching a general exception using the Exception class.

# Store text that cannot be converted into an integer.
sensor_reading = "unavailable"

# Begin a block containing code that might raise an exception.
try:

    # Attempt to convert the sensor reading into an integer.
    numeric_reading = int(sensor_reading)

    # Display the converted reading.
    print("Sensor reading:", numeric_reading)

# Catch an exception belonging to the Exception class hierarchy.
except Exception as general_error:

    # Display the actual exception type.
    print("Exception type:", type(general_error).__name__)

    # Display the exception message.
    print("Exception message:", general_error)

# Display a message after the exception handling structure.
print("Sensor reading process completed.")


# CODE PURPOSE: Demonstrate how an exception propagates from a function to its caller.

# Define a function that performs a division.
def calculate_network_ratio():

    # Store the numerator.
    ratio_numerator = 100

    # Store a divisor that causes an exception.
    ratio_divisor = 0

    # Attempt the division without handling the exception inside the function.
    ratio_result = ratio_numerator / ratio_divisor

    # Return the result if the division succeeds.
    return ratio_result


# Begin a block that calls the function and handles its exception.
try:

    # Call the function.
    network_ratio = calculate_network_ratio()

    # Display the returned result.
    print("Network ratio:", network_ratio)

# Catch the exception that propagates from the function.
except ZeroDivisionError:

    # Display a message explaining the failure.
    print("The calculation failed inside the function.")

# Display a message after the exception handling structure.
print("Network monitoring process completed.")


# CODE PURPOSE: Demonstrate catching an exception temporarily and re-raising it.

# Define a function that performs a calculation.
def calculate_device_load():

    # Begin a block containing code that might raise an exception.
    try:

        # Store the device's total capacity.
        device_capacity = 100

        # Store a divisor that causes an exception.
        active_connections = 0

        # Attempt to calculate a load ratio.
        load_ratio = device_capacity / active_connections

        # Return the calculated ratio.
        return load_ratio

    # Catch a ZeroDivisionError inside the function.
    except ZeroDivisionError:

        # Display a message before passing the exception onward.
        print("The device load calculation encountered an error.")

        # Re-raise the original exception.
        raise


# Begin a block that calls the function.
try:

    # Call the function.
    calculated_load = calculate_device_load()

    # Display the result if successful.
    print("Device load:", calculated_load)

# Catch the re-raised ZeroDivisionError.
except ZeroDivisionError:

    # Display the final error-handling message.
    print("The calling code received the exception.")

# Display a completion message.
print("Device load monitoring completed.")


# CODE PURPOSE: Compare dictionary access methods that prevent KeyError exceptions.

# Create a dictionary containing network device information.
router_details = {
    "name": "Main Router",
    "online": True
}

# Attempt to access a key that exists in the dictionary.
router_name = router_details["name"]

# Display the value retrieved through direct access.
print("Device name:", router_name)

# Use get() to access a key that does not exist.
router_ip = router_details.get("ip_address")

# Display the value returned by get().
print("IP address:", router_ip)

# Use get() with a fallback value for a missing key.
router_ip_fallback = router_details.get("ip_address", "IP address unavailable")

# Display the fallback value.
print("IP address with fallback:", router_ip_fallback)

# Check whether the IP address key exists in the dictionary.
router_has_ip = "ip_address" in router_details

# Display the result of the membership check.
print("IP address key exists:", router_has_ip)

# Access the IP address only if the key exists.
if "ip_address" in router_details:

    # Retrieve the IP address after confirming that the key exists.
    verified_router_ip = router_details["ip_address"]

    # Display the retrieved IP address.
    print("Verified IP address:", verified_router_ip)

# Handle the situation where the key does not exist.
else:

    # Display a message explaining why the value was not retrieved.
    print("No IP address has been configured.")

# Display a completion message.
print("Dictionary access experiment completed.")


# CODE PURPOSE: Demonstrate handling a FileNotFoundError when accessing a missing file.

# Store the name of a file that does not exist.
configuration_file = "missing_device_config.txt"

# Begin a block containing an operation that might raise an exception.
try:

    # Attempt to open the configuration file in read mode.
    with open(configuration_file, "r", encoding="utf-8") as configuration_reader:

        # Read the contents of the configuration file.
        configuration_contents = configuration_reader.read()

        # Display the contents retrieved from the file.
        print("Configuration contents:", configuration_contents)

# Catch the exception raised when the file cannot be found.
except FileNotFoundError as file_access_error:

    # Display the exception message.
    print("File access error:", file_access_error)

# Display a completion message.
print("Configuration reading process completed.")


# CODE PURPOSE: Demonstrate how to define, raise, and handle a custom exception.

# Define a custom exception by inheriting from Python's Exception class.
class InvalidDeviceStatusError(Exception):

    # Define the constructor for the custom exception.
    def __init__(self, status_value):

        # Initialise the parent Exception class with an error message.
        super().__init__(f"Unsupported device status: {status_value}")

# Define a function that validates a device status.


def validate_device_status(status_value):

    # Define the device statuses accepted by the system.
    accepted_statuses = ["online", "offline", "maintenance"]

    # Check whether the supplied status is unsupported.
    if status_value not in accepted_statuses:

        # Raise our custom exception when the status is invalid.
        raise InvalidDeviceStatusError(status_value)

    # Return a confirmation when the status is accepted.
    return "Device status is valid."


# Begin a block that attempts to validate a device status.
try:

    # Supply a status that is not in the accepted list.
    device_status_input = "sleeping"

    # Validate the supplied device status.
    status_validation_result = validate_device_status(device_status_input)

    # Display the validation result if successful.
    print(status_validation_result)

# Catch the custom exception.
except InvalidDeviceStatusError as status_validation_error:

    # Display the custom exception message.
    print("Device validation error:", status_validation_error)

# Display a completion message.
print("Device status validation completed.")


# CODE PURPOSE: Demonstrate why catching a specific exception is good practice.

# Store a value that cannot be converted into an integer.
specific_input_value = "network"

# Begin a block containing an operation that might fail.
try:

    # Attempt to convert the supplied value into an integer.
    specific_converted_value = int(specific_input_value)

    # Display the converted value if successful.
    print("Converted value:", specific_converted_value)

# Catch only the exception associated with invalid conversion.
except ValueError as specific_conversion_error:

    # Display a meaningful error message.
    print("Conversion failed:", specific_conversion_error)

# Display a completion message.
print("Specific exception handling completed.")


# CODE PURPOSE: Demonstrate how broad exception handling can hide different errors.

# Store a value that cannot be converted into an integer.
broad_input_value = "network"

# Begin a block containing an operation that might fail.
try:

    # Attempt to convert the supplied value into an integer.
    broad_converted_value = int(broad_input_value)

    # Display the converted value if successful.
    print("Converted value:", broad_converted_value)

# Catch any ordinary exception raised by the operation.
except Exception as broad_conversion_error:

    # Display the exception type.
    print("An error occurred:", type(broad_conversion_error).__name__)

    # Display the exception message.
    print("Error details:", broad_conversion_error)

# Display a completion message.
print("Broad exception handling completed.")


# CODE PURPOSE: Demonstrate the danger of silently ignoring exceptions.

# Store a value that cannot be converted into an integer.
silent_input_value = "unavailable"

# Begin a block containing an operation that might fail.
try:

    # Attempt to convert the supplied value into an integer.
    silent_converted_value = int(silent_input_value)

# Catch the conversion exception without doing anything.
except ValueError:

    # Use pass to intentionally perform no action.
    pass

# Display a message suggesting that processing has completed.
print("Data processing completed.")

