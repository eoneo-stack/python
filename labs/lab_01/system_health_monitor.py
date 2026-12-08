
# CODE PURPOSE: Build a command-line utility that monitors system disk health.

"""System Health Monitor: retrieves system and disk information and assesses storage health."""

# Import the platform module to retrieve operating system information.
import platform

# Import the shutil module to retrieve disk usage information.
import shutil


# Define a function for retrieving basic operating system information.
def get_system_info():
    """Return the name of the operating system."""
    # Retrieve the operating system name.
    operating_system = platform.system()

    # Return the operating system name.
    return operating_system


# Define a function for retrieving disk space information.
def get_disk_info():
    """Return the total, used and free disk space in bytes."""
    # Retrieve disk usage information from the C drive.
    disk_information = shutil.disk_usage("C:/")

    # Separate the returned values into individual variables.
    total_bytes, used_bytes, free_bytes = disk_information

    # Return all three disk measurements.
    return total_bytes, used_bytes, free_bytes


# Define a function for converting bytes into gigabytes.
def bytes_to_gb(bytes_value):
    """Convert a storage value from bytes into gigabytes."""
    # Divide the byte value by 1024 raised to the power of three.
    gigabytes = bytes_value / (1024 ** 3)

    # Return the converted value.
    return gigabytes


# Define a function for calculating disk utilization.
def calculate_disk_usage_percentage(used_bytes, total_bytes):
    """Calculate the percentage of total disk space currently in use."""
    # Divide used storage by total storage and multiply by 100.
    usage_percentage = (used_bytes / total_bytes) * 100

    # Return the calculated usage percentage.
    return usage_percentage


# Define a function for assessing disk storage health.
def check_storage_health(usage_percentage):
    """Return a health status based on disk utilization percentage."""
    # Check whether disk utilization is below 85 percent.
    if usage_percentage < 85:
        # Return a healthy status.
        return "Healthy"

    # Check whether disk utilization is below 95 percent.
    elif usage_percentage < 95:
        # Return a warning status.
        return "Warning"

    # Handle disk utilization of 95 percent or higher.
    else:
        # Return a critical status.
        return "Critical"


disk_total, disk_used, disk_free = get_disk_info()

usage_percent = calculate_disk_usage_percentage(disk_used, disk_total)

# Displaying the system information, disk information, and converting bytes to gigabytes.


print("Operating System:", get_system_info())

print("Total Storage:", bytes_to_gb(disk_total), "GB")
print("Used Disk Space:", bytes_to_gb(disk_used), "GB")
print("Free Disk Space:", bytes_to_gb(disk_free), "GB")
print("Disk Usage Percentage:", usage_percent, "%")
print("Storage Health Status:", check_storage_health(usage_percent))
