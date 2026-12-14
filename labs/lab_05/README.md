# Python Lab 05 — Functions

## Overview

Functions are reusable blocks of code designed to perform specific tasks. They help organize programs into smaller, manageable units, reduce repetition, and make code easier to maintain.

A function can receive input, process information, and return a result. Functions can also call other functions, work with variables in different scopes, and accept flexible numbers of arguments.

This lab covers the fundamental mechanics of Python functions, from defining and calling functions to working with parameters, return values, scope, and variable-length arguments.

## Objectives

- Understand function definition and execution.
- Define and call reusable functions.
- Work with parameters and arguments.
- Use positional, keyword, and default arguments.
- Understand required arguments and argument errors.
- Return values from functions.
- Distinguish `return` from `print()`.
- Understand how `return` affects function execution.
- Use conditional return statements.
- Call functions from other functions.
- Understand local and global variable scope.
- Use the `global` keyword.
- Accept variable-length positional arguments with `*args`.
- Accept variable-length keyword arguments with `**kwargs`.

---

## 1. Function Fundamentals

### What is a function?

A function is a named, reusable block of code that performs a particular task.

Functions are defined using the `def` keyword, followed by a function name, parentheses, and a colon. The function body contains the instructions to execute when the function is called.

```python
# CODE PURPOSE: Demonstrate a basic function definition and call.

def inspect_function():  # Define a function named inspect_function.
    print("Function execution has started.")  # Execute this instruction when the function is called.
    print("Function execution has finished.")  # Execute another instruction.

inspect_function()  # Call the function to execute its body.
```

**Key terminology**

| Term | Definition |
|---|---|
| Function | A reusable block of code designed to perform a task. |
| Function definition | The code that creates a function. |
| Function call | An instruction that requests a function's execution. |
| Function body | The indented instructions inside a function. |
| `def` | Python keyword used to define a function. |

**Defining vs calling**

Defining a function does not normally execute its body. The body executes when the function is called.

A function can be called multiple times after being defined. Each call executes its instructions again.

---

## 2. Parameters and Arguments

Functions can receive information from the code that calls them.

- **Parameter:** A variable declared in a function definition to receive information.
- **Argument:** The actual value supplied when a function is called.

```python
# CODE PURPOSE: Demonstrate parameters and arguments.

def monitor_device(device_name):  # Define a function with a parameter named device_name.
    print(f"Monitoring device: {device_name}")  # Use the received value.

monitor_device("Router-01")  # Supply an argument to the function.
monitor_device("Switch-02")  # Supply a different argument.
monitor_device("Server-03")  # Supply another argument.
```

The parameter `device_name` receives a different argument during each call.

### Multiple parameters

Functions can define multiple parameters to receive different pieces of information.

```python
# CODE PURPOSE: Demonstrate a function with multiple parameters.

def report_server_metrics(server_name, cpu_usage, memory_usage):  # Define three parameters.
    print(f"Server: {server_name}")  # Display the server name.
    print(f"CPU usage: {cpu_usage}%")  # Display CPU usage.
    print(f"Memory usage: {memory_usage}%")  # Display memory usage.

report_server_metrics("Server-A", 65, 72)  # Supply three positional arguments.
report_server_metrics("Server-B", 38, 54)  # Supply another set of arguments.
```

### Positional arguments

Positional arguments are assigned to parameters according to their position in the function call.

```python
# CODE PURPOSE: Demonstrate positional arguments.

def configure_network_interface(interface_name, ip_address, subnet_mask):  # Define three parameters.
    print(f"Interface: {interface_name}")  # Display the interface name.
    print(f"IP address: {ip_address}")  # Display the IP address.
    print(f"Subnet mask: {subnet_mask}")  # Display the subnet mask.

configure_network_interface("Ethernet-01", "192.168.1.10", "255.255.255.0")  # Supply arguments in parameter order.
```

### Keyword arguments

Keyword arguments associate values with parameters by name rather than relying on their position.

```python
# CODE PURPOSE: Demonstrate keyword arguments.

def configure_network_interface(interface_name, ip_address, subnet_mask):  # Define three parameters.
    print(f"Interface: {interface_name}")  # Display the interface name.
    print(f"IP address: {ip_address}")  # Display the IP address.
    print(f"Subnet mask: {subnet_mask}")  # Display the subnet mask.

configure_network_interface(  # Call the function using keyword arguments.
    subnet_mask="255.255.255.0",  # Assign a value by parameter name.
    interface_name="Ethernet-01",  # Assign a value by parameter name.
    ip_address="192.168.1.10"  # Assign a value by parameter name.
)
```

Keyword arguments can be supplied in a different order because Python matches each value to its named parameter.

### Default parameter values

A parameter can have a default value. The default is used when the caller does not provide an argument for that parameter.

```python
# CODE PURPOSE: Demonstrate default parameter values.

def monitor_database(database_name, connection_timeout=30):  # Define a parameter with a default value.
    print(f"Database: {database_name}")  # Display the database name.
    print(f"Connection timeout: {connection_timeout} seconds")  # Display the timeout.

monitor_database("ProductionDB")  # Use the default timeout.
monitor_database("TestingDB", 60)  # Override the default positionally.
monitor_database("DevelopmentDB", connection_timeout=15)  # Override the default using a keyword argument.
```

A default parameter value is used only when the corresponding argument is omitted. The caller can supply a different value.

### Missing required arguments

Parameters without default values are required parameters. A function call must provide the required arguments.

If a required argument is missing, Python raises a `TypeError`.

```python
# CODE PURPOSE: Demonstrate the error raised when a required argument is missing.

def calculate_storage_usage(total_storage, used_storage):  # Define two required parameters.
    return total_storage - used_storage  # Calculate remaining storage.

calculate_storage_usage(500, 320)  # Supply both required arguments.
calculate_storage_usage(500)  # Omit used_storage and trigger a TypeError.
```

Python checks whether the function call supplies the required arguments before executing the function body.

---

## 3. Returning Values

The `return` statement sends a value from a function back to the code that called it.

```python
# CODE PURPOSE: Demonstrate returning a calculated value from a function.

def calculate_remaining_capacity(total_capacity, occupied_capacity):  # Define a function with two parameters.
    remaining_capacity = total_capacity - occupied_capacity  # Calculate remaining capacity.
    return remaining_capacity  # Return the calculated result.

available_capacity = calculate_remaining_capacity(1000, 650)  # Store the returned value.
print(available_capacity)  # Display the returned value.
print(available_capacity * 2)  # Reuse the returned value in another calculation.
```

A returned value can be:

- Assigned to a variable.
- Used directly in an expression.
- Passed as an argument to another function.
- Returned by another function.

### `return` vs `print()`

`print()` and `return` serve different purposes.

| `print()` | `return` |
|---|---|
| Displays information in the console. | Sends a value back to the caller. |
| Does not automatically provide a result to the caller. | Makes the returned value available to the caller. |
| A function can print without returning a value. | A function can return without printing anything. |

If a function finishes without explicitly returning a value, Python implicitly returns `None`.

```python
# CODE PURPOSE: Demonstrate the difference between print() and return.

def display_power_consumption(device_power):  # Define a function that displays a result.
    power_consumption = device_power * 2  # Calculate power consumption.
    print(power_consumption)  # Display the result.

def return_power_consumption(device_power):  # Define a function that returns a result.
    power_consumption = device_power * 2  # Calculate power consumption.
    return power_consumption  # Return the calculated result.

display_result = display_power_consumption(150)  # Capture the implicit return value.
returned_result = return_power_consumption(150)  # Capture the explicit return value.

print(display_result)  # Display None.
print(returned_result)  # Display 300.
```

### Return terminates function execution

When Python executes a `return` statement, the current function call terminates immediately.

Instructions after that executed `return` are not reached.

```python
# CODE PURPOSE: Demonstrate how return terminates function execution.

def inspect_sensor_reading(sensor_value):  # Define a function that processes a sensor reading.
    print("Sensor reading received.")  # Display a message before returning.
    processed_value = sensor_value * 2  # Process the sensor reading.
    return processed_value  # Return the result and terminate execution.
    print("This instruction will not execute.")  # This instruction is unreachable.

processed_sensor_value = inspect_sensor_reading(45)  # Call the function and capture its result.
print(processed_sensor_value)  # Display the returned value.
```

### Multiple return statements

A function can contain multiple `return` statements to produce different results depending on conditions.

Only the first reached `return` executes during a particular function call.

```python
# CODE PURPOSE: Demonstrate conditional execution through multiple return statements.

def evaluate_server_load(cpu_percentage):  # Define a function that evaluates CPU usage.
    if cpu_percentage >= 90:  # Check for critical CPU usage.
        return "Critical"  # Return the critical status.
    if cpu_percentage >= 70:  # Check for warning-level CPU usage.
        return "Warning"  # Return the warning status.
    return "Normal"  # Return the normal status.

print(evaluate_server_load(95))  # Evaluate a critical reading.
print(evaluate_server_load(75))  # Evaluate a warning reading.
print(evaluate_server_load(40))  # Evaluate a normal reading.
```

---

## 4. Functions Calling Other Functions

A function can call another function as part of its execution.

This allows larger operations to be divided into smaller functions with specific responsibilities.

```python
# CODE PURPOSE: Demonstrate one function calling another function.

def calculate_data_transfer(file_size_mb, transfer_rate_mbps):  # Define a function that calculates transfer duration.
    file_size_megabits = file_size_mb * 8  # Convert megabytes into megabits.
    transfer_duration = file_size_megabits / transfer_rate_mbps  # Calculate duration in seconds.
    return transfer_duration  # Return the calculated duration.

def estimate_download_completion(file_size_mb, transfer_rate_mbps):  # Define a second function.
    duration = calculate_data_transfer(file_size_mb, transfer_rate_mbps)  # Call the first function.
    return duration  # Return the received result.

download_duration = estimate_download_completion(100, 20)  # Call the second function.
print(f"Transfer duration: {download_duration} seconds")  # Display the returned result.
```

The execution sequence is:

1. The outer function is called.
2. The inner function is called from its body.
3. The inner function executes and returns a value.
4. Execution continues in the outer function.
5. The outer function returns its result to its caller.

This is a foundation for breaking complex operations into smaller, reusable components.

---

## 5. Variable Scope

Variable scope determines where a variable name can be accessed.

The two scopes covered in this lab are local scope and global scope.

### Local variables

A local variable is created inside a function and is accessible within that function's local scope.

```python
# CODE PURPOSE: Demonstrate local variable scope.

def calculate_processor_temperature(ambient_temperature):  # Define a function with a parameter.
    processor_temperature = ambient_temperature + 35  # Create a local variable.
    print(processor_temperature)  # Access the local variable inside the function.

calculate_processor_temperature(25)  # Call the function.
```

The name `processor_temperature` is local to the function. It is not automatically accessible as a name outside the function.

### Global variables

A global variable is defined outside functions, at the module level.

A function can read a global variable without declaring it as global.

```python
# CODE PURPOSE: Demonstrate reading a global variable inside a function.

network_operating_region = "East Africa"  # Define a global variable.

def display_network_region():  # Define a function.
    print(network_operating_region)  # Read the global variable.

display_network_region()  # Call the function.
print(network_operating_region)  # Access the global variable outside the function.
```

### Local assignment using the same name as a global variable

Assigning a value to a name inside a function normally makes that name local to the function, unless explicitly declared otherwise.

A local variable can therefore have the same name as a global variable without changing the global value.

```python
# CODE PURPOSE: Demonstrate local assignment when a global variable has the same name.

server_operating_status = "Online"  # Define a global variable.

def update_server_status():  # Define a function.
    server_operating_status = "Offline"  # Create a local variable with the same name.
    print(server_operating_status)  # Display the local value.

update_server_status()  # Call the function.
print(server_operating_status)  # Display the unchanged global value.
```

### The `global` keyword

The `global` keyword tells Python that an assignment inside a function should target a variable in the global scope.

```python
# CODE PURPOSE: Demonstrate modifying a global variable using the global keyword.

database_connection_status = "Disconnected"  # Define a global variable.

def connect_to_database():  # Define a function.
    global database_connection_status  # Declare the global variable.
    database_connection_status = "Connected"  # Assign a new value to the global variable.
    print(database_connection_status)  # Display the updated value.

connect_to_database()  # Call the function.
print(database_connection_status)  # Display the updated global value.
```

The `global` keyword is needed for assignment to a global name from within a function. It is not needed simply to read that name.

Global state should be used deliberately because functions that depend heavily on shared global variables can become harder to test and maintain.

---

## 6. Variable-Length Arguments

Functions can accept a variable number of arguments using `*args` and `**kwargs`.

### `*args` — Variable-length positional arguments

The `*args` syntax collects additional positional arguments into a tuple.

The name `args` is conventional; the asterisk is what enables this behaviour.

```python
# CODE PURPOSE: Demonstrate variable-length positional arguments using *args.

def calculate_network_latency_average(*latency_readings):  # Accept a variable number of positional arguments.
    total_latency = sum(latency_readings)  # Calculate the sum of the readings.
    reading_count = len(latency_readings)  # Count the readings.
    average_latency = total_latency / reading_count  # Calculate the average.
    print(f"Latency readings: {latency_readings}")  # Display the collected tuple.
    print(f"Average latency: {average_latency} ms")  # Display the average.

calculate_network_latency_average(18, 22, 15)  # Supply three positional arguments.
calculate_network_latency_average(25, 30, 20, 35, 40)  # Supply five positional arguments.
calculate_network_latency_average(12, 16)  # Supply two positional arguments.
```

Inside the function, `latency_readings` is a tuple containing all the positional arguments supplied to the call.

### `**kwargs` — Variable-length keyword arguments

The `**kwargs` syntax collects additional keyword arguments into a dictionary.

The name `kwargs` is conventional; the double asterisk enables this behaviour.

```python
# CODE PURPOSE: Demonstrate variable-length keyword arguments using **kwargs.

def report_server_configuration(**server_configuration):  # Accept a variable number of keyword arguments.
    print(f"Configuration received: {server_configuration}")  # Display the collected dictionary.
    print(f"Server name: {server_configuration['server_name']}")  # Retrieve the server name.
    print(f"Operating system: {server_configuration['operating_system']}")  # Retrieve the operating system.
    print(f"Memory: {server_configuration['memory_gb']} GB")  # Retrieve the installed memory.

report_server_configuration(server_name="Server-A", operating_system="Linux", memory_gb=32)  # Supply three keyword arguments.
report_server_configuration(server_name="Server-B", operating_system="Windows", memory_gb=64, location="Kampala")  # Supply four keyword arguments.
```

Inside the function, `server_configuration` is a dictionary.

Each keyword argument becomes a dictionary key, and its supplied value becomes the corresponding dictionary value.

Additional keyword arguments are collected even when the function does not explicitly access every entry.

### `*args` vs `**kwargs`

| Feature | `*args` | `**kwargs` |
|---|---|---|
| Argument type | Positional | Keyword |
| Collection type | Tuple | Dictionary |
| Example | `function(10, 20, 30)` | `function(cpu=65, memory=72)` |
| Conventional parameter name | `args` | `kwargs` |

---

## 7. Experiments

| Experiment | Concept |
|---:|---|
| 01 | Defining and calling functions |
| 02 | Repeated function calls |
| 03 | Parameters and arguments |
| 04 | Multiple parameters |
| 05 | Positional and keyword arguments |
| 06 | Default parameter values |
| 07 | Missing required arguments |
| 08 | Returning values |
| 09 | `return` vs `print()` |
| 10 | Return terminates execution |
| 11 | Multiple return statements |
| 12 | Functions calling other functions |
| 13 | Local variable scope |
| 14 | Reading global variables |
| 15 | Local assignment and global names |
| 16 | The `global` keyword |
| 17 | Variable-length positional arguments (`*args`) |
| 18 | Variable-length keyword arguments (`**kwargs`) |

---

## 8. Other Concepts to Consider

The following concepts extend the understanding of Python functions and can be explored in future labs or when relevant to practical development.

### Argument handling
- Argument unpacking using `*` and `**` when calling functions.
- Positional-only parameters using `/`.
- Keyword-only parameters using `*`.
- Function parameter ordering rules.

### Function design and behaviour
- Recursion and recursive function calls.
- Lambda functions and anonymous functions.
- Docstrings and function documentation.
- Type annotations for parameters and return values.
- Function design, responsibilities, and reusable interfaces.

### Advanced function concepts
- First-class functions.
- Higher-order functions.
- Closures and enclosing scopes.
- Decorators.
- Generators and `yield`.
- Functional programming patterns.

---

## 9. Practical Applications

Functions are used throughout software engineering to divide complex operations into manageable components.

Examples include:

| Engineering area | Function applications |
|---|---|
| Systems engineering | Collecting system metrics, checking resource availability, and processing system status. |
| Network engineering | Calculating transfer durations, evaluating latency, and monitoring connectivity. |
| Data engineering | Cleaning, transforming, validating, and processing datasets. |
| AI engineering | Preparing model inputs, processing outputs, validating results, and coordinating operations. |
| Application development | Handling user input, business logic, calculations, and application behaviour. |

A well-designed function should have a clear responsibility, meaningful parameters, and predictable behaviour.

---

## 10. Key Takeaways

- A function is defined using `def` and executed through a function call.
- Parameters are defined in the function signature; arguments are supplied during a call.
- Positional arguments are matched by order, while keyword arguments are matched by name.
- Default values allow arguments to be omitted when appropriate.
- Missing required arguments raise a `TypeError`.
- `return` provides a value to the caller; `print()` displays information.
- An executed `return` terminates the current function call.
- Multiple return statements can handle different execution paths.
- Functions can call other functions and use their returned values.
- Local and global variables belong to different scopes.
- The `global` keyword allows assignment to a global variable inside a function.
- `*args` collects variable-length positional arguments into a tuple.
- `**kwargs` collects variable-length keyword arguments into a dictionary.

**Functions provide a foundation for structuring programs into reusable, understandable, and maintainable units of behaviour.**
