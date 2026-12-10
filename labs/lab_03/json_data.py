# CODE PURPOSE: Exploring how python stores structured information using dictionaries.

# A dictionary containing information about a device
import json
device_info = {
    "name": "Router",
    "manufacturer": "Cisco",
    "ip_address": "192.168.1.1",
    "online": True,
    'ports': 4,
}

# Display the device information
print(f"Device Information: {device_info}")

# Display the device name using the key 'name'
print(f"Device Name: {device_info['name']}")

# Display the device's online status using the key 'online'
print(f"Device Online Status: {device_info['online']}")

# Display the data type of the device_info variable
print(f"Data Type of device_info: {type(device_info)}")

# CODE PURPOSE: Exploring how to convert a dictionary to a JSON string

# Import python's built-in json module

# Convert the device_info dictionary to a JSON-formatted string
device_info_json = json.dumps(device_info)
print(f"Device Information (JSON): {device_info_json}")
print(f"Data Type of device_info_json: {type(device_info_json)}")

# CODE PURPOSE: Exploring how to convert a JSON string back to a dictionary
device_info_back = json.loads(device_info_json)
print(f"Device Information (Dictionary): {device_info_back}")
print(f"Data Type of device_info_back: {type(device_info_back)}")
print(f"Restored Manufacturer: {device_info_back['manufacturer']}")

# CODE PURPOSE: Exploring how to write a dictionary to a JSON file

# Open a file named 'device_info.json' in write mode using UTF-8 encoding
with open('device_info.json', 'w', encoding='utf-8') as json_file:
    # Write the device_info dictionary to the file in JSON format
    json.dump(device_info, json_file, ensure_ascii=False, indent=4)
    print("Device information has been written to 'device_info.json'.")

# CODE PURPOSE: Exploring reading JSON data from an existing JSON file

# Open the 'device_info.json' file in read mode using UTF-8 encoding
with open('device_info.json', 'r', encoding='utf-8') as json_file:
    # Load the JSON data from the file and convert it back to a dictionary
    loaded_device_info = json.load(json_file)
    print(f"Loaded Device Information: {loaded_device_info}")
    print(f"Data Type of loaded_device_info: {type(loaded_device_info)}")

    # Retrieve and display the IP address from the loaded dictionary
    print(f"Loaded Device IP Address: {loaded_device_info['ip_address']}")


# CODE PURPOSE: Exploring how python handles invalid JSON data and error handling

# Define a string that is not valid JSON
INVALID_JSON = '{"name": "Router", "online": true'

# Attempt to load the invalid JSON string and handle any potential errors
try:

    # Convert the invalid JSON string to a dictionary
    invalid_data = json.loads(INVALID_JSON)

    print(f"Invalid Data: {invalid_data}")

# If an error occurs during the conversion, catch the exception and display an error message
except json.JSONDecodeError as error:
    print(f"Error decoding JSON: {error}")


# CODE PURPOSE: Exploring nested dictionaries and lists as structures used in JSON

# Create a nested dictionary containing nested network device information
network_device = {
    "name": "Core Router",
    "manufacturer": "Cisco",
    "network": {
        "ip_address": "192.168.1.1",
        "subnet_mask": "255.255.255.0",
        "gateway": "192.168.1.254",
    },
    "interfaces": [
        {
            "name": "GigabitEthernet0/0",
            "status": "active",
            "speed_mbps": 1000
        },
        {
            "name": "GigabitEthernet0/1",
            "status": "inactive",
            "speed_mbps": 1000
        }
    ]
}

# Display the complete network device information
print(f"Network Device Information: {network_device}")

# Retrieve and display the IP address from the nested 'network' dictionary
print(f"Network Device IP Address: {network_device['network']['ip_address']}")

# Retrieve and display the status of the first interface from the 'interfaces' list
print(f"First Interface Status: {network_device['interfaces'][0]['status']}")

# Retrieve and display the speed of the second interface from the 'interfaces' list
print(
    f"Second Interface Speed: {network_device['interfaces'][1]['speed_mbps']}")

# Convert the nested network_device dictionary to a JSON-formatted string
network_device_json = json.dumps(network_device, indent=4)
print(f"Network Device as JSON: {network_device_json}")

# CODE PURPOSE: Exploring how python handles missing keys in dictionaries and error handling

# Create a dictionary with some missing keys
partial_device_info = {
    "name": "Router",
    "ip_address": "192.168.1.1"
}

# Attempt to access a missing key and handle the potential KeyError
try:

    print(f"Manufacturer: {partial_device_info['manufacturer']}")
except KeyError as error:
    print(f"Key not found: {error}")

print("Manufacturer using get method:",
      partial_device_info.get('manufacturer'))
print("Manufacturer using get method with default:",
      partial_device_info.get('manufacturer', 'Not specified'))


# CODE PURPOSE: Exploring how JSON null values map to Python's None type and vice versa

# Create a JSON string with a null value
JSON_WITH_NULL = '{"name": "Router", "gateway": null, "online": true}'

# Convert the JSON string to a Python dictionary
data_with_null = json.loads(JSON_WITH_NULL)

gateway_value = data_with_null['gateway']

print(f"Device Data: {data_with_null}")
print(f"Gateway Value: {gateway_value}")
print(f"Data Type of Gateway Value: {type(gateway_value)}")
print(f"Is Gateway Value None? {gateway_value is None}")

restored_json_with_null = json.dumps(data_with_null)
print(f"Restored JSON with null: {restored_json_with_null}")


# CODE PURPOSE: Exploring updating existing values in a dictionary

print(f"Original Device Info: {data_with_null}")

data_with_null["name"] = "Enterprise Router"

data_with_null["gateway"] = "192.168.1.254"

print(f"Updated Device Info: {data_with_null}")

