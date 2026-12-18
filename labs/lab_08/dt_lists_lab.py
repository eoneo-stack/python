
# EXPERIMENT 01: Creating and inspecting a list

# CODE PURPOSE: Investigate how Python stores multiple related values in a single collection and identifies its data type.

# Create a collection of tools available to an AI agent.
agent_tools = ["web_search", "file_reader", "code_executor", "data_analyzer"]

# Display the complete collection.
# print(agent_tools)

# Inspect the data type of the collection.
# print(type(agent_tools))


# EXPERIMENT 02: Storing different data types in one list

# CODE PURPOSE: Investigate whether a Python list can contain values of different data types.

# Create a list containing different types of agent configuration data.
agent_configuration = ["code_executor", 30, 0.85, True]

# Display the complete list.
# print(agent_configuration)

# Inspect the data type of each individual item.
# print(type(agent_configuration[0]))
# print(type(agent_configuration[1]))
# print(type(agent_configuration[2]))
# print(type(agent_configuration[3]))


# EXPERIMENT 03: Modifying list contents

# CODE PURPOSE: Investigate whether a list can be changed after it has been created.

# Create an initial collection of available agent tools.
available_tools = ["web_search", "file_reader", "code_executor"]

# Display the original collection.
# print("Before modification:", available_tools)

# Replace the second item in the collection with a different tool.
available_tools[1] = "database_reader"

# Display the modified collection.
# print("After modification:", available_tools)


# EXPERIMENT 04: Adding items to a list

# CODE PURPOSE: Investigate how a list grows when new elements are appended.

# Create an initial collection of agent tools.
registered_tools = ["web_search", "file_reader"]

# Display the initial collection.
# print("Before adding:", registered_tools)

# Append a new tool to the end of the collection.
registered_tools.append("code_executor")

# Display the collection after adding the new tool.
# print("After adding:", registered_tools)

# Display the number of items currently in the collection.
# print("Number of tools:", len(registered_tools))


# EXPERIMENT 05: Assigning and inserting list elements

# CODE PURPOSE: Investigate the difference between replacing an existing element and inserting a new one.

# Create a list containing two registered tools.
# tool_registry = ["web_search", "file_reader"]

# Display the original list.
# print("Original:", tool_registry)

# Attempt to assign a value to an index that does not exist.
# tool_registry[2] = "code_executor"

# Display the list after the assignment.
# print("After assignment:", tool_registry)


# EXPERIMENT 06: Inserting an item at a specific position

# CODE PURPOSE: Investigate how to add an item at a chosen position without replacing an existing item.

# Create a list of registered agent tools.
active_tools = ["web_search", "code_executor"]

# Display the original list.
# print("Before insertion:", active_tools)

# Insert a new tool at index 1.
active_tools.insert(1, "file_reader")

# Display the list after insertion.
# print("After insertion:", active_tools)


# EXPERIMENT 07: Removing an item by value

# CODE PURPOSE: Investigate how Python removes a specific element from a list.

# Create a collection of registered agent tools.
registered_tools = ["web_search", "file_reader",
                    "code_executor", "data_analyzer"]

# Display the original collection.
# print("Before removal:", registered_tools)

# Remove the tool named file_reader.
registered_tools.remove("file_reader")

# Display the collection after removal.
# print("After removal:", registered_tools)


# EXPERIMENT 08: Removing an item by index

# CODE PURPOSE: Investigate how pop() removes an element using its index and returns the removed value.

# Create a collection of registered agent tools.
agent_tool_list = ["web_search", "file_reader",
                   "code_executor", "data_analyzer"]

# Display the original collection.
# print("Before removal:", agent_tool_list)

# Remove the element at index 2 and store the returned value.
removed_tool = agent_tool_list.pop(2)

# Display the removed element.
# print("Removed tool:", removed_tool)

# Display the remaining collection.
# print("Remaining tools:", agent_tool_list)


# EXPERIMENT 09: Removing the last item with pop()

# CODE PURPOSE: Investigate what pop() does when no index is supplied.

# Create a collection of registered agent tools.
available_agent_tools = ["web_search", "file_reader", "code_executor"]

# Display the original collection.
# print("Before removal:", available_agent_tools)

# Remove and capture the last element.
last_removed_tool = available_agent_tools.pop()

# Display the removed element.
# print("Removed tool:", last_removed_tool)

# Display the remaining collection.
# print("Remaining tools:", available_agent_tools)


# EXPERIMENT 10: Checking list membership

# CODE PURPOSE: Investigate how Python checks whether a particular value exists in a list.

# Create a collection of available agent tools.
agent_tool_registry = ["web_search", "file_reader", "code_executor"]

# Check whether a particular tool exists in the collection.
# print("Is file_reader registered?", "file_reader" in agent_tool_registry)

# Check whether another tool exists in the collection.
# print("Is database_reader registered?",
# "database_reader" in agent_tool_registry)


# EXPERIMENT 11: Checking whether an item is absent

# CODE PURPOSE: Investigate how Python checks that a value does not exist in a list.

# Create a collection of registered AI agent tools.
registered_agent_tools = ["web_search", "file_reader", "code_executor"]

# Check whether a tool is absent from the collection.
# print("Is database_reader absent?",
# "database_reader" not in registered_agent_tools)

# Check whether another tool is absent from the collection.
# print("Is file_reader absent?", "file_reader" not in registered_agent_tools)


# EXPERIMENT 12: Counting occurrences of an item

# CODE PURPOSE: Investigate how Python counts how many times a value appears in a list.

# Create a collection containing repeated tool registrations.
agent_tool_history = ["web_search", "file_reader",
                      "web_search", "code_executor", "web_search"]

# Count how many times web_search appears.
search_tool_count = agent_tool_history.count("web_search")

# Display the occurrence count.
# print("web_search occurrences:", search_tool_count)


# EXPERIMENT 13: Sorting a list

# CODE PURPOSE: Investigate how Python rearranges list elements into sorted order.

# Create a collection of agent tools.
unsorted_tools = ["web_search", "code_executor",
                  "database_reader", "file_reader"]

# Display the original order.
# print("Before sorting:", unsorted_tools)

# Sort the list alphabetically in place.
unsorted_tools.sort()

# Display the new order.
# print("After sorting:", unsorted_tools)


# EXPERIMENT 14: Reversing a list

# CODE PURPOSE: Investigate how Python reverses the current order of list elements.

# Create a collection of agent tools.
agent_tools_order = ["web_search", "file_reader",
                     "code_executor", "database_reader"]

# Display the original order.
# print("Before reversing:", agent_tools_order)

# Reverse the order of elements in the original list.
agent_tools_order.reverse()

# Display the reversed order.
# print("After reversing:", agent_tools_order)


# EXPERIMENT 15: Extracting elements with list slicing

# CODE PURPOSE: Investigate how Python retrieves a range of elements from a list.

# Create a collection of available agent tools.
agent_tools = ["web_search", "file_reader",
               "code_executor", "database_reader", "model_runner"]

# Retrieve elements from index 1 up to, but not including, index 4.
selected_tools = agent_tools[1:4]

# Display the original collection.
# print("Original list:", agent_tools)

# Display the extracted portion.
# print("Selected tools:", selected_tools)

# Display the number of elements in the extracted portion.
# print("Selected count:", len(selected_tools))


# EXPERIMENT 16: Omitting slice boundaries

# CODE PURPOSE: Investigate how Python interprets omitted start and stop indices in a slice.

# Create a collection of registered agent tools.
tool_collection = ["web_search", "file_reader",
                   "code_executor", "database_reader", "model_runner"]

# Retrieve elements from the beginning up to index 3.
first_tools = tool_collection[:3]

# Retrieve elements from index 2 through to the end.
remaining_tools = tool_collection[2:]

# Retrieve the entire collection.
all_tools = tool_collection[:]

# Display each slice.
# print("First three tools:", first_tools)
# print("From index 2 onward:", remaining_tools)
# print("Entire collection:", all_tools)


# EXPERIMENT 17: Replacing elements through slice assignment

# CODE PURPOSE: Investigate how slice assignment changes a range of elements in a mutable list.

# Create a collection of registered agent tools.
tool_registry = ["web_search", "file_reader",
                 "code_executor", "database_reader"]

# Display the original collection.
# print("Before:", tool_registry)

# Replace the elements at indices 1 and 2.
tool_registry[1:3] = ["model_runner", "data_analyzer"]

# Display the modified collection.
# print("After:", tool_registry)


# EXPERIMENT 18: Changing list length through slice assignment

# CODE PURPOSE: Investigate what happens when slice assignment replaces a range with a different number of elements.

# Create a collection of registered agent tools.
agent_tools_registry = ["web_search", "file_reader",
                        "code_executor", "database_reader"]

# Display the original collection and its length.
# print("Before:", agent_tools_registry)
# print("Original length:", len(agent_tools_registry))

# Replace two elements with three new elements.
agent_tools_registry[1:3] = ["model_runner", "data_analyzer", "api_connector"]

# Display the modified collection and its length.
# print("After:", agent_tools_registry)
# print("New length:", len(agent_tools_registry))


# EXPERIMENT 19: Deleting a range of list elements

# CODE PURPOSE: Investigate how del removes a selected range of elements from a list.

# Create a list of navigation routes for a front-end application.
navigation_routes = ["/", "/products", "/products/new",
                     "/products/archive", "/about", "/contact"]

# Display the original navigation routes.
# print("Before:", navigation_routes)

# Delete the routes at indices 2 and 3.
del navigation_routes[2:4]

# Display the remaining navigation routes.
# print("After:", navigation_routes)

# Display the number of remaining routes.
# print("Remaining routes:", len(navigation_routes))


# EXPERIMENT 20: Accessing elements in nested lists

# CODE PURPOSE: Investigate how to access elements stored inside a list that is itself contained in another list.

# Define rows of components in a design-system layout.
design_layout = [
    ["Header", "Navigation", "Search"],
    ["Sidebar", "Main Content", "Inspector"],
    ["Footer", "Status Bar", "Actions"]
]

# Display the complete layout.
# print("Complete layout:", design_layout)

# Access the second row.
# print("Second row:", design_layout[1])

# Access the main content component in the second row.
# print("Main content:", design_layout[1][1])


# EXPERIMENT 21: Modifying elements inside nested lists

# CODE PURPOSE: Investigate how modifying an inner list affects the containing nested list.

# Define a layout containing rows of interface components.
interface_layout = [
    ["Header", "Navigation", "Search"],
    ["Sidebar", "Main Content", "Inspector"],
    ["Footer", "Status Bar", "Actions"]
]

# Display the original layout.
# print("Before:", interface_layout)

# Replace the Main Content component with Dashboard.
interface_layout[1][1] = "Dashboard"

# Display the modified layout.
# print("After:", interface_layout)

# Display the modified second row.
# print("Updated row:", interface_layout[1])


# EXPERIMENT 22: Creating and accessing tuples

# CODE PURPOSE: Investigate tuple creation, element access, and tuple length.

# Define fixed dimensions for a design component.
component_dimensions = (320, 180, 12)

# Display the complete tuple.
# print("Dimensions:", component_dimensions)

# Access the component width.
# print("Width:", component_dimensions[0])

# Access the component height.
# print("Height:", component_dimensions[1])

# Access the component border radius.
# print("Border radius:", component_dimensions[2])

# Display the number of values in the tuple.
# print("Number of dimensions:", len(component_dimensions))


# EXPERIMENT 23: Testing tuple immutability

# CODE PURPOSE: Investigate what happens when an existing tuple element is reassigned.

# Define a fixed component configuration.
component_config = ("PrimaryButton", "green", 48)

# Display the original configuration.
# print("Before:", component_config)

# Attempt to change the component color.
# component_config[1] = "blue"

# Display the resulting configuration.
# print("After:", component_config)


# EXPERIMENT 24: Tuple packing and unpacking

# CODE PURPOSE: Investigate how multiple values can be grouped into a tuple and assigned to separate variables.

# Pack system measurements into a tuple.
system_metrics = (68.5, 72.0, 45.3)

# Display the packed measurements.
# print("System metrics:", system_metrics)

# Unpack the measurements into individual variables.
cpu_usage, memory_usage, disk_usage = system_metrics

# Display each measurement separately.
# print("CPU usage:", cpu_usage)
# print("Memory usage:", memory_usage)
# print("Disk usage:", disk_usage)


# EXPERIMENT 25: Returning multiple values from a function

# CODE PURPOSE: Investigate how a function can return multiple values as a tuple.

# Define a function that calculates response information.
def analyze_api_response(response_times):

    # Calculate the average response time.
    average_time = sum(response_times) / len(response_times)

    # Find the fastest response time.
    fastest_time = min(response_times)

    # Find the slowest response time.
    slowest_time = max(response_times)

    # Return all three measurements.
    return average_time, fastest_time, slowest_time


# Define response times recorded by a backend service.
api_response_times = [120, 95, 180, 110, 145]

# Receive and unpack the returned values.
average, fastest, slowest = analyze_api_response(api_response_times)

# Display the calculated measurements.
print("Average response time:", average)
print("Fastest response time:", fastest)
print("Slowest response time:", slowest)

