
# CODE PURPOSE: Experiment 01 - Investigate function definition and execution.

def inspect_function():  # Define a function named inspect_function.
    # Display a message when the function executes.
    print("Function execution has started.")
    # Display another message when the function executes.
    print("Function execution has finished.")


# Display a message before the function definition.
# print("Program execution begins.")

# inspect_function()  # Call the function and request its execution.

# Display a message after the function call.
# print("Program execution continues.")


# CODE PURPOSE: Experiment 02 - Demonstrate repeated execution of one function definition.

def display_server_status():  # Define a function for displaying server status.
    # Display the server's current status.
    print("Server status: Operational.")


# display_server_status()  # Execute the function for the first time.

# display_server_status()  # Execute the same function for the second time.

# display_server_status()  # Execute the same function for the third time.


# CODE PURPOSE: Experiment 03 - Investigate how functions receive information through parameters.

# Define a function with a parameter named device_name.
def monitor_device(device_name):
    # Display the device name received by the function.
    print(f"Monitoring device: {device_name}")


# Call the function and provide Router-01 as an argument.
# monitor_device("Router-01")

# Call the function and provide Switch-02 as an argument.
# monitor_device("Switch-02")

# Call the function and provide Server-03 as an argument.
# monitor_device("Server-03")


# CODE PURPOSE: Experiment 04 - Investigate functions with multiple parameters.

# Define a function with three parameters.
def report_server_metrics(server_name, cpu_usage, memory_usage):
    print(f"Server: {server_name}")  # Display the server name received.
    print(f"CPU usage: {cpu_usage}%")  # Display the CPU usage received.
    # Display the memory usage received.
    print(f"Memory usage: {memory_usage}%")


# Call the function with three corresponding arguments.
# report_server_metrics("Server-A", 65, 72)

# Call the function with another set of arguments.
# report_server_metrics("Server-B", 38, 54)


# CODE PURPOSE: Experiment 05 - Compare positional arguments with keyword arguments.

# Define three parameters.
def configure_network_interface(interface_name, ip_address, subnet_mask):
    print(f"Interface: {interface_name}")  # Display the interface name.
    print(f"IP address: {ip_address}")  # Display the IP address.
    print(f"Subnet mask: {subnet_mask}")  # Display the subnet mask.


# Supply positional arguments.
# configure_network_interface("Ethernet0", "192.168.1.10", "255.255.255.0")

# Supply keyword arguments in a different order.
# configure_network_interface(subnet_mask="255.255.255.0",
    # interface_name = "Ethernet1", ip_address = "192.168.1.20")


# CODE PURPOSE: Experiment 06 - Investigate default parameter values.

# Define a function with a default timeout of 30 seconds.
def monitor_database(database_name, connection_timeout=30):
    print(f"Database: {database_name}")  # Display the database name.
    # Display the connection timeout.
    print(f"Connection timeout: {connection_timeout} seconds")


# Call the function without supplying the optional timeout.
# monitor_database("ProductionDB")

# Call the function with a different timeout.
# monitor_database("TestingDB", 60)

# Override the default using a keyword argument.
# monitor_database("DevelopmentDB", connection_timeout=15)


# CODE PURPOSE: Experiment 07 - Investigate missing required function arguments.

# Define a function requiring two parameters.
def calculate_storage_usage(total_storage, used_storage):
    # Calculate the remaining storage.
    available_storage = total_storage - used_storage
    # Display the calculated storage.
    print(f"Available storage: {available_storage} GB")


# Call the function with both required arguments.
# calculate_storage_usage(500, 320)

# Call the function with one required argument missing.
# calculate_storage_usage(500)


# CODE PURPOSE: Experiment 08 - Investigate how functions return calculated values.

# Define a function with two parameters.
def calculate_remaining_capacity(total_capacity, occupied_capacity):
    # Calculate the remaining capacity.
    remaining_capacity = total_capacity - occupied_capacity
    return remaining_capacity  # Return the calculated value to the caller.


# Call the function and assign its returned value.
# available_capacity = calculate_remaining_capacity(1000, 650)

# Display the value stored by the calling code.
# print(f"Available capacity: {available_capacity} GB")

# Use the returned value in another calculation.
# print(f"Twice the available capacity: {available_capacity * 2} GB")


# CODE PURPOSE: Experiment 09 - Compare printing a result with returning a result.

# Define a function that displays a calculation.
def display_power_consumption(device_power):
    calculated_power = device_power * 2  # Calculate twice the supplied power.
    # Display the calculated result.
    print(f"Displayed power: {calculated_power} watts")


# Define another function that returns a calculation.
def return_power_consumption(device_power):
    calculated_power = device_power * 2  # Calculate twice the supplied power.
    return calculated_power  # Return the calculated result.


# Call the displaying function and capture its outcome.
# displayed_power_result = display_power_consumption(150)

# Call the returning function and capture its outcome.
# returned_power_result = return_power_consumption(150)

# Display what the first function call produced as its outcome.
# print(f"Captured display result: {displayed_power_result}")

# Display what the second function call produced as its outcome.
# print(f"Captured return result: {returned_power_result}")


# CODE PURPOSE: Experiment 10 - Investigate how return affects function execution flow.

# Define a function that receives a sensor reading.
def inspect_sensor_reading(sensor_value):
    # Indicate that function execution has started.
    print("Sensor reading received.")
    # Return the calculated value and investigate what happens afterward.
    # return sensor_value * 2
    # Check whether execution reaches this instruction.
    # print("Sensor processing completed.")


# Call the function and capture its returned value.
# processed_sensor_value = inspect_sensor_reading(45)

# Display the returned value.
# print(f"Processed sensor value: {processed_sensor_value}")


# CODE PURPOSE: Experiment 11 - Investigate multiple return statements and conditional execution.

# Define a function that receives CPU usage.
def evaluate_server_load(cpu_percentage):
    if cpu_percentage >= 90:  # Check whether CPU usage is critically high.
        return "Critical"  # Return Critical and terminate the function.

    if cpu_percentage >= 70:  # Check whether CPU usage is high.
        return "Warning"  # Return Warning and terminate the function.

    # Return Normal if neither preceding condition was satisfied.
    return "Normal"


# Evaluate a server with 95 percent CPU usage.
# server_load_alpha = evaluate_server_load(95)
# Evaluate a server with 75 percent CPU usage.
# server_load_beta = evaluate_server_load(75)
# Evaluate a server with 40 percent CPU usage.
# server_load_gamma = evaluate_server_load(40)

# Display the first server's classification.
# print(f"Server Alpha: {server_load_alpha}")
# Display the second server's classification.
# print(f"Server Beta: {server_load_beta}")
# Display the third server's classification.
# print(f"Server Gamma: {server_load_gamma}")


# CODE PURPOSE: Experiment 12 - Investigate how one function can call another function.

# Define a function that calculates transfer duration.
def calculate_data_transfer(file_size_mb, transfer_rate_mbps):
    # Convert file size from megabytes to megabits.
    file_size_megabits = file_size_mb * 8
    # Calculate transfer duration in seconds.
    transfer_duration = file_size_megabits / transfer_rate_mbps
    return transfer_duration  # Return the calculated duration.


# Define another function that estimates download completion.
def estimate_download_completion(file_size_mb, transfer_rate_mbps):
    # Call the first function and receive its result.
    download_seconds = calculate_data_transfer(
        file_size_mb, transfer_rate_mbps)
    return download_seconds  # Return the received duration.


# Call the second function with download information.
# download_completion_time = estimate_download_completion(100, 20)

# Display the estimated duration.
# print(f"Estimated download duration: {download_completion_time} seconds")


# CODE PURPOSE: Experiment 13 - Investigate local variable scope.

# Define a function receiving ambient temperature.
def calculate_processor_temperature(ambient_temperature):
    # Create a variable inside the function.
    processor_temperature = ambient_temperature + 35
    # Display the calculated temperature.
    print(f"Processor temperature: {processor_temperature}°C")


# Call the function with an ambient temperature of 25 degrees Celsius.
# calculate_processor_temperature(25)

# Attempt to access the variable created inside the function.
# print(processor_temperature)


# CODE PURPOSE: Experiment 14 - Investigate access to global variables from functions.
# Define a variable in the global scope.
network_operating_region = "East Africa"


def display_network_region():  # Define a function without parameters.
    # Access the global variable inside the function.
    print(f"Operating region: {network_operating_region}")


# display_network_region()  # Call the function to display the global variable.

# Access the same variable outside the function.
# print(f"Global variable outside function: {network_operating_region}")


# CODE PURPOSE: Experiment 15 - Investigate local assignment versus global variable modification.
# Define a global variable representing server status.
server_operating_status = "Online"


# Define a function that attempts to update the server status.
def update_server_status():
    # Assign a new value to a variable with the same name inside the function.
    server_operating_status = "Offline"
    # Display the function's local variable.
    print(f"Status inside function: {server_operating_status}")


# update_server_status()  # Call the function.

# Display the original global variable.
# print(f"Status outside function: {server_operating_status}")


# CODE PURPOSE: Experiment 16 - Investigate global variable modification using the global keyword.
# Define a global variable representing database connection status.
database_connection_status = "Disconnected"


# Define a function that will update the global connection status.
def establish_database_connection():
    # Declare that assignments to this name refer to the global variable.
    global database_connection_status
    database_connection_status = "Connected"  # Modify the global variable.
    # Display the updated status inside the function.
    print(f"Status inside function: {database_connection_status}")


# Call the function to establish the connection.
# establish_database_connection()

# Display the global variable after the function call.
# print(f"Status outside function: {database_connection_status}")


# CODE PURPOSE: Experiment 17 - Investigate variable-length positional arguments using *args.

# Define a function that accepts a variable number of positional arguments.
def calculate_network_latency_average(*latency_readings):
    # Calculate the sum of all received latency readings.
    total_latency = sum(latency_readings)
    # Count the received latency readings.
    number_of_readings = len(latency_readings)
    # Calculate the average latency.
    average_latency = total_latency / number_of_readings
    # Display all received readings.
    print(f"Latency readings: {latency_readings}")
    # Display the calculated average.
    print(f"Average latency: {average_latency} ms")


# Call the function with three arguments.
calculate_network_latency_average(18, 22, 15)

# Call the function with five arguments.
calculate_network_latency_average(25, 30, 20, 35, 40)

# Call the function with two arguments.
calculate_network_latency_average(12, 16)

