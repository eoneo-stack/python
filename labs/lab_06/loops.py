# ============================================================
# EXPERIMENT 01: INTRODUCTION TO LOOPS
# ============================================================

# CODE PURPOSE: Observe how a loop repeatedly executes an instruction.

for repetition_number in range(5):  # Define five repetitions.
    print("Python is executing this instruction.")  # Execute the instruction.


# ============================================================
# EXPERIMENT 02: TRACKING LOOP EXECUTION
# ============================================================

# CODE PURPOSE: Observe how a loop variable changes across iterations.

counting_number = 0  # Initialize a variable to track the current count.

for current_number in range(1, 6):  # Supply five consecutive numbers to the loop.
    counting_number = counting_number + 1  # Track the number of completed iterations.
    print(f"Iteration {counting_number}: Current number is {current_number}")  # Display execution details.


# ============================================================
# EXPERIMENT 03: ITERATING OVER SEQUENCES
# ============================================================

# CODE PURPOSE: Observe how a for loop processes items in a list.

network_devices = ["Router", "Switch", "Firewall", "Access Point"]  # Define a list of network devices.

for device in network_devices:  # Retrieve each device from the list.
    print(f"Device detected: {device}")  # Display the current device.


# ============================================================
# EXPERIMENT 04: ITERATING OVER STRINGS
# ============================================================

# CODE PURPOSE: Observe how a for loop processes individual characters in a string.

network_name = "MAKERERE"  # Define a string representing a network name.

for character in network_name:  # Retrieve each character individually.
    print(character)  # Display the current character.


# ============================================================
# EXPERIMENT 05: LOOPS WITH CONDITIONS
# ============================================================

# CODE PURPOSE: Filter items during iteration using a conditional statement.

network_inventory = ["Router", "Switch", "Firewall", "Router", "Access Point"]  # Define network inventory.

for network_device in network_inventory:  # Process each device individually.
    if network_device == "Router":  # Check whether the current device is a router.
        print(f"Router found: {network_device}")  # Display matching devices.


# ============================================================
# EXPERIMENT 06: ACCUMULATION USING LOOPS
# ============================================================

# CODE PURPOSE: Calculate the cumulative total of network traffic measurements.

traffic_measurements = [120, 250, 180, 300, 150]  # Define network traffic measurements in MB.
total_traffic = 0  # Initialize the accumulator.

for measurement in traffic_measurements:  # Process each measurement.
    total_traffic = total_traffic + measurement  # Add the current measurement to the accumulated total.

print(f"Total network traffic: {total_traffic} MB")  # Display the final accumulated total.


# ============================================================
# EXPERIMENT 07: NESTED LOOPS
# ============================================================

# CODE PURPOSE: Observe how an inner loop executes within an outer loop.

network_devices_nested_intro = ["Router", "Switch", "Firewall"]  # Define network devices.
network_interfaces = ["Ethernet", "Wireless"]  # Define available interface types.

for device in network_devices_nested_intro:  # Process each network device.
    print(f"\nDevice: {device}")  # Display the current device.

    for interface in network_interfaces:  # Process interfaces for the current device.
        print(f"Interface: {interface}")  # Display the current interface.


# ============================================================
# EXPERIMENT 08: BREAK STATEMENT
# ============================================================

# CODE PURPOSE: Stop loop execution when a specified condition is met.

network_status = ["Online", "Online", "Offline", "Online", "Online"]  # Define network device statuses.

for device_status in network_status:  # Examine each device status.
    print(f"Checking device: {device_status}")  # Display the current status.

    if device_status == "Offline":  # Check whether the device is offline.
        print("Offline device detected. Stopping inspection.")  # Display the reason for stopping.
        break  # Immediately terminate the loop.

print("Network inspection finished.")  # Execute after the loop terminates.


# ============================================================
# EXPERIMENT 09: CONTINUE STATEMENT
# ============================================================

# CODE PURPOSE: Skip the remaining instructions for an item when a condition is met.

device_statuses = ["Online", "Offline", "Online", "Offline", "Online"]  # Define device statuses.

for inspected_status in device_statuses:  # Process each device status.
    print(f"Checking device: {inspected_status}")  # Display the current status.

    if inspected_status == "Offline":  # Check whether the current device is offline.
        print("Device unavailable. Skipping.")  # Explain why the remaining instructions are skipped.
        continue  # Skip the remaining instructions in this iteration.

    print("Device is available.")  # Execute only when the device is online.

print("Network inspection finished.")  # Execute after the loop finishes.


# ============================================================
# EXPERIMENT 10: WHILE LOOP
# ============================================================

# CODE PURPOSE: Observe how a while loop repeats instructions while a condition remains true.

connection_attempts = 0  # Initialize the number of connection attempts.

while connection_attempts < 5:  # Continue looping while attempts are fewer than five.
    connection_attempts = connection_attempts + 1  # Increase the number of attempts.
    print(f"Connection attempt: {connection_attempts}")  # Display the current attempt.

print("Connection attempts completed.")  # Execute after the condition becomes false.


# ============================================================
# EXPERIMENT 11: WHILE LOOP WITH A CONDITION
# ============================================================

# CODE PURPOSE: Repeat a monitoring operation until a specified condition is satisfied.

connection_status = "Connecting"  # Initialize the connection status.
monitoring_cycle = 0  # Initialize the number of monitoring cycles.

while connection_status != "Connected":  # Continue while the connection is not established.
    monitoring_cycle = monitoring_cycle + 1  # Record another monitoring cycle.
    print(f"Monitoring cycle: {monitoring_cycle}")  # Display the current monitoring cycle.

    if monitoring_cycle == 3:  # Check whether three monitoring cycles have occurred.
        connection_status = "Connected"  # Update the connection status.

print("Network connection established.")  # Display the result after the loop ends.


# ============================================================
# EXPERIMENT 12: WHILE LOOP CONTROLLED BY USER INPUT
# ============================================================

# CODE PURPOSE: Observe how user input can determine when a while loop terminates.

monitoring_command = "start"  # Initialize the command so the loop can begin.

while monitoring_command != "stop":  # Continue until the user enters the stop command.
    monitoring_command = input("Enter a monitoring command (type 'stop' to exit): ")  # Request a command from the user.
    print(f"Command received: {monitoring_command}")  # Display the command entered.

print("Monitoring session ended.")  # Execute after the loop terminates.


# ============================================================
# EXPERIMENT 13: FOR LOOP VS WHILE LOOP
# ============================================================

# CODE PURPOSE: Compare how for and while loops repeat a fixed number of times.

# FOR LOOP

for for_attempt in range(1, 4):  # Supply three values for the loop to process.
    print(f"For loop attempt: {for_attempt}")  # Display the current attempt.

# WHILE LOOP

while_attempt = 0  # Initialize the counter.

while while_attempt < 3:  # Continue while the counter is below three.
    while_attempt = while_attempt + 1  # Increase the counter.
    print(f"While loop attempt: {while_attempt}")  # Display the current attempt.


# ============================================================
# EXPERIMENT 14: ELSE CLAUSE IN LOOPS
# ============================================================

# CODE PURPOSE: Observe when the else clause executes after a loop finishes.

network_devices_checked = ["Router", "Switch", "Firewall"]  # Define network devices to inspect.

for checked_device in network_devices_checked:  # Process each network device.
    print(f"Checking device: {checked_device}")  # Display the device being checked.

else:  # Execute after the loop completes normally.
    print("All network devices have been checked.")  # Display the completion message.


# ============================================================
# EXPERIMENT 15: LOOP ELSE WITH BREAK
# ============================================================

# CODE PURPOSE: Distinguish between a loop that finds a target and one that completes without finding it.

inventory_devices = ["Router", "Switch", "Firewall", "Access Point"]  # Define the available network devices.
target_device = "Modem"  # Define the device to search for.

for inventory_device in inventory_devices:  # Examine each device in the inventory.
    print(f"Checking: {inventory_device}")  # Display the current device.

    if inventory_device == target_device:  # Check whether the current device matches the target.
        print(f"{target_device} found in inventory.")  # Report the successful search.
        break  # Stop searching once the target is found.

else:  # Execute only if the loop finishes without encountering break.
    print(f"{target_device} was not found in inventory.")  # Report an unsuccessful search.


# ============================================================
# EXPERIMENT 16: LOOP CONTROL IN NESTED LOOPS
# ============================================================

# CODE PURPOSE: Observe how break affects an inner loop without terminating its outer loop.

network_devices_nested = ["Router", "Switch", "Firewall"]  # Define network devices.
network_checks_nested = ["Power", "Connectivity", "Configuration"]  # Define checks for each device.

for current_network_device in network_devices_nested:  # Process each network device.
    print(f"\nInspecting: {current_network_device}")  # Display the current device.

    for current_network_check in network_checks_nested:  # Perform checks on the current device.
        print(f"Checking: {current_network_check}")  # Display the current check.

        if current_network_check == "Connectivity":  # Check whether the connectivity check has been reached.
            print("Stopping checks for this device.")  # Explain why the inner loop is stopping.
            break  # Terminate the inner loop.

print("\nNetwork inspection completed.")  # Execute after both loops finish.

