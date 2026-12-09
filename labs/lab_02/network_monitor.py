
# CODE PURPOSE: Test whether the computer can establish an outbound network connection.

# Import the socket module to access network communication capabilities.
import socket

# Import the subprocess module to execute external system commands
import subprocess

# Define the destination server's IP address.
HOST = "1.1.1.1"

# Define the destination server's HTTPS port.
PORT = 443

# Attempt to establish a network connection and handle possible failures.
try:
    # Create a TCP connection with a timeout of five seconds.
    connection = socket.create_connection((HOST, PORT), timeout=5)

    # Close the connection after successfully establishing it.
    connection.close()

    # Report that the destination server is reachable.
    print("Internet connectivity: AVAILABLE")

# Handle cases where the connection cannot be established.
except OSError as error:

    # Report that the connection failed and display the underlying error.
    print(f"Internet connectivity: UNAVAILABLE ({error})")


# CODE PURPOSE: Execute a network ping and extract actual latency measurements.

# Execute Windows ping four times and capture its output.
ping_result = subprocess.run(
    ["ping", "-n", "4", HOST], capture_output=True, text=True, check=False)

# Create an empty list to store successful latency measurements.
latencies = []

# Divide the captured output into individual lines.
lines = ping_result.stdout.splitlines()

# Examine each line returned by the ping command.
for line in lines:

    # Identify lines containing successful ping responses.
    if "Reply from" in line and "time=" in line:

        # Divide the response into individual components.
        parts = line.split()

        # Find the component containing the latency measurement.
        for part in parts:

            # Check whether the current component contains the latency value.
            if part.startswith("time="):

                # Remove the time= prefix and milliseconds suffix.
                latency_text = part.replace("time=", "").replace("ms", "")

                # Convert the extracted latency into an integer.
                latency = int(latency_text)

                # Add the measurement to our latency list.
                latencies.append(latency)

# Check whether at least one successful measurement was collected.
if latencies:

    # Calculate the minimum measured latency.
    minimum = min(latencies)

    # Calculate the maximum measured latency.
    maximum = max(latencies)

    # Calculate the arithmetic mean of the measurements.
    average = sum(latencies) / len(latencies)

    # Display the collected latency measurements.
    print(f"Latency measurements: {latencies}")

    # Display the minimum latency.
    print(f"Minimum latency: {minimum} ms")

    # Display the maximum latency.
    print(f"Maximum latency: {maximum} ms")

    # Display the average latency.
    print(f"Average latency: {average:.2f} ms")

# Handle situations where no successful measurements were collected.
else:

    # Report that no latency measurements are available.
    print("No successful ping responses received.")


# CODE PURPOSE: Calculate packet loss using actual ping measurements.

# Retrieve the total number of packets sent from the ping statistics.
for line in lines:

    # Identify the line containing the packet statistics.
    if "Packets:" in line:

        # Divide the statistics line into individual components.
        parts = line.split()

        # Extract the total number of packets sent.
        packets_sent = int(parts[3].replace(",", ""))

        # Stop searching after finding the packet statistics.
        break

# Count the successful ping responses.
packets_received = len(latencies)

# Calculate the number of packets that were lost.
packets_lost = packets_sent - packets_received

# Calculate packet loss as a percentage.
packet_loss = (packets_lost / packets_sent) * 100

# Display the packet statistics.
print(f"Packets sent: {packets_sent}")
print(f"Packets received: {packets_received}")
print(f"Packets lost: {packets_lost}")
print(f"Packet loss: {packet_loss:.2f}%")

