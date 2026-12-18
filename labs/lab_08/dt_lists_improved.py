# ==================================================================================================
# IMPROVED SUBMISSION: DESIGN SYSTEM COMPONENT REGISTRY
# ==================================================================================================

# CODE PURPOSE: Demonstrate list operations used to manage a design-system component registry.

# Create a list of the six components initially maintained by the design system.
interface_components = ["Navbar", "Tabs", "Button", "Dropdown", "Modal", "Toast"]

# Display the original registry and its length.
print(f"Original interface components: {interface_components}")
print(f"Number of original components: {len(interface_components)}")

# Add Tooltip to the end of the registry.
interface_components.append("Tooltip")

# Insert Sidebar at index 1, before Tabs.
interface_components.insert(1, "Sidebar")

# Remove Modal by its value.
interface_components.remove("Modal")

# Remove the component at index 0 and capture the returned value.
removed_component = interface_components.pop(0)

# Display the component returned by pop().
print(f"Component removed with pop(): {removed_component}")

# Check whether Breadcrumbs exists in the registry.
print("Are Breadcrumbs included in the design system?", "Breadcrumbs" in interface_components)

# Count the occurrences of Toast in the registry.
toast_count = interface_components.count("Toast")
print(f"Number of times Toast appears in the registry: {toast_count}")

# Sort the registry alphabetically in place.
interface_components.sort()

# Reverse the sorted registry in place.
interface_components.reverse()

# Create a separate list containing a slice of the registry.
input_components = interface_components[4:]
print(f"Input component selection before slice assignment: {input_components}")
print(f"Input selection length before slice assignment: {len(input_components)}")

# Replace one selected element with two elements to increase the selection's length.
input_components[0:1] = ["TextField", "Checkbox"]

# Display the updated selection and its new length.
print(f"Input component selection after slice assignment: {input_components}")
print(f"Input selection length after slice assignment: {len(input_components)}")

# Display the registry before deleting a range.
print(f"Registry before deletion: {interface_components}")

# Delete the elements at indices 1, 2, and 3 from the registry.
del interface_components[1:4]

# Display the registry after deleting the selected range.
print(f"Registry after deletion: {interface_components}")

# Create a nested list representing three sections of a component registry.
grouped_registry = [
    ["Navbar", "Sidebar", "Tabs"],
    ["Button", "Forms", "Dropdown"],
    ["Modal", "Toast", "Tooltip"]
]

# Display the second section of the grouped registry.
print(f"Second section before modification: {grouped_registry[1]}")

# Replace Forms with Checkbox in the second section.
grouped_registry[1][1] = "Checkbox"

# Display the modified section and the replacement value.
print(f"Second section after modification: {grouped_registry[1]}")
print(f"Replacement component: {grouped_registry[1][1]}")
