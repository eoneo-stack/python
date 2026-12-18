# ==================================================================================================
# EXPECTED SOLUTION: DESIGN SYSTEM COMPONENT REGISTRY
# ==================================================================================================

# CODE PURPOSE: Provide one complete reference implementation for the independent lists challenge.

# Define the initial collection of reusable interface components.
component_registry = ["Navbar", "Tabs", "Button", "Dropdown", "Modal", "Toast"]

# Print the initial collection and its size.
print("Initial registry:", component_registry)
print("Initial component count:", len(component_registry))

# Add a Tooltip component to the end of the collection.
component_registry.append("Tooltip")

# Place a Sidebar component at index 1.
component_registry.insert(1, "Sidebar")

# Remove the Modal component by matching its value.
component_registry.remove("Modal")

# Remove the first component and retain the value returned by pop().
first_removed_component = component_registry.pop(0)

# Report which component was removed.
print("Removed component:", first_removed_component)

# Test whether the registry contains a Breadcrumbs component.
has_breadcrumbs = "Breadcrumbs" in component_registry
print("Contains Breadcrumbs:", has_breadcrumbs)

# Count how many Toast components are currently registered.
toast_occurrences = component_registry.count("Toast")
print("Toast occurrences:", toast_occurrences)

# Arrange the component names in ascending alphabetical order.
component_registry.sort()
print("Alphabetically sorted registry:", component_registry)

# Reverse the current order of the registry.
component_registry.reverse()
print("Reversed registry:", component_registry)

# Extract a separate list containing the final three components.
selected_components = component_registry[-3:]
print("Selected components:", selected_components)

# Replace two selected elements with three new components.
selected_components[0:2] = ["TextField", "Checkbox", "RadioButton"]

# Show the selected list after its length has changed.
print("Selection after slice assignment:", selected_components)
print("Selection length:", len(selected_components))

# Show the full registry before removing a range.
print("Registry before range deletion:", component_registry)

# Delete the elements in the slice from index 1 up to, but not including, index 3.
del component_registry[1:3]

# Show the registry after range deletion.
print("Registry after range deletion:", component_registry)

# Organize components into three nested sections.
component_groups = [
    ["Navbar", "Sidebar", "Tabs"],
    ["Button", "Forms", "Dropdown"],
    ["Modal", "Toast", "Tooltip"]
]

# Print the second group before changing it.
print("Second group before modification:", component_groups[1])

# Replace the second component in the second group.
component_groups[1][1] = "Checkbox"

# Print the updated group and the component now stored at that position.
print("Second group after modification:", component_groups[1])
print("Updated component at index 1:", component_groups[1][1])
