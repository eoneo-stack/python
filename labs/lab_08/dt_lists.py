# ==================================================================================================

#  A design system that maintains a registry of reusable interface components using lists

# ==================================================================================================

# A list of six initial interface components the design system maintains
INITIAL_INTERFACE_COMPONENTS = [
    "Navbar", "Tabs", "Button", "Dropdown", "Modal", "Toast"]

# Display the original component registry and its lengths
print(f"Original interface components: {INITIAL_INTERFACE_COMPONENTS}")
print(f"Number of original components: {len(INITIAL_INTERFACE_COMPONENTS)}")

# Adding Tooltip to the  end of the registry list
INITIAL_INTERFACE_COMPONENTS.append("Tooltip")

# Inserting Sidebar just Before tabs
INITIAL_INTERFACE_COMPONENTS.insert(1, "Sidebar")

# Removing modal from the registry
INITIAL_INTERFACE_COMPONENTS.remove("Modal")

# Removing Navbar from the registry
INITIAL_INTERFACE_COMPONENTS.pop(0)

# Checking whether Breadcrumbs exist in the registry
print("Are breadcrumbs included in the desing system?",
      "Breadcrumbs" in INITIAL_INTERFACE_COMPONENTS)

# Checking how many times Toast appears
TOAST_COUNT = INITIAL_INTERFACE_COMPONENTS.count("Toast")
print(f"Number of times toast appears in the registry: {TOAST_COUNT}")

# Reorganizing the library to alphabetical order
INITIAL_INTERFACE_COMPONENTS.sort()

# Reversing the registry order
INITIAL_INTERFACE_COMPONENTS.reverse()

# Slicing out the input components
INPUT_COMPONENTS = INITIAL_INTERFACE_COMPONENTS[4:]
print(f"Input components: {INPUT_COMPONENTS}")

# updating our input_components list using slicing
INPUT_COMPONENTS[:] = ["Forms", "Checkbox"]
print(f"Input components: {INPUT_COMPONENTS}")

# Deleting some components from our initial registry
print(f"Before: {INITIAL_INTERFACE_COMPONENTS}")
del INITIAL_INTERFACE_COMPONENTS[1:4]
print(f"after: {INITIAL_INTERFACE_COMPONENTS}")

# Nested list
GROUPED_REGISTRY = [
    ["Navbar", "Sidebar", "Tabs"],
    ["Button", "Forms", "Dropdown"],
    ["Modal", "Toast", "Tooltip"]
]

print(f" Our input components include: {GROUPED_REGISTRY[1]} ")

GROUPED_REGISTRY[1][1] = "Checkbox"

print(
    f" Our new input components include: {GROUPED_REGISTRY[1]}, We replaced the forms component with {GROUPED_REGISTRY[1][1]}")
