# Python Mastery — Lab 08: Lists

**Warp:** Fundamentals / Beginner  
**Lab category:** Data Structures  
**Date:** 17 December 2026  
**Status:** Experiments completed; independent challenge completed and reviewed  
**Primary experiment file:** `dt_lists_labs.py`

---

# 1. Introduction

Lists are the first data structure studied in this stage of the Python mastery journey.

The objective of this lab was to develop a thorough understanding of Python lists: how they are created, how they store and organize information, how their elements are accessed, and how their contents can be modified during program execution.

Lists are among the most fundamental structures in Python. They appear throughout application development, data processing, automation, AI systems, backend services and machine-learning workflows.

However, learning lists is not simply about memorizing methods such as `append()`, `remove()` and `sort()`.

A strong understanding requires knowing:

- What a list represents.
- How Python organizes elements inside a list.
- How indexing and positions work.
- What mutability means in practice.
- How different operations affect the original collection.
- How list length changes.
- How slices select and replace ranges.
- How nested lists represent grouped information.
- When a list is an appropriate data structure for an engineering problem.

This lab approached these concepts through individual experiments, followed by an independent implementation challenge.

The emphasis was on understanding the mechanics behind the operations rather than simply producing code that works.

# 2. Learning objectives

The objectives of this lab were to develop the ability to:

1. Create and initialize lists.
2. Understand the characteristics of lists.
3. Store multiple values, including values of different data types.
4. Access elements using positive indexing.
5. Understand zero-based indexing.
6. Modify existing elements.
7. Understand list mutability.
8. Distinguish element replacement from insertion.
9. Add elements using `append()`.
10. Insert elements using `insert()`.
11. Remove elements using `remove()`.
12. Remove and retrieve elements using `pop()`.
13. Understand indexing errors.
14. Test membership using `in` and `not in`.
15. Count occurrences using `count()`.
16. Sort lists using `sort()`.
17. Reverse lists using `reverse()`.
18. Access portions of lists using slicing.
19. Understand slice boundaries and omitted boundaries.
20. Modify lists using slice assignment.
21. Understand how slice assignment affects list length.
22. Delete ranges of elements using `del`.
23. Create nested lists.
24. Access and modify elements inside nested lists.
25. Apply these concepts to a complete engineering-oriented problem.

# 3. Understanding lists

## 3.1 What is a list?

A list is an ordered, mutable collection of objects in Python.

It allows a program to store multiple values under a single variable.

A list is created using square brackets:

```python
# Create a list of interface components.
interface_components = ["Navbar", "Button", "Modal"]

# Display the list.
print(interface_components)
```

The output is:

```text
['Navbar', 'Button', 'Modal']
```

Instead of creating a separate variable for every component, we can organize related values into one collection.

This becomes particularly useful when the number of elements is not fixed or when a program needs to process multiple values together.

### Important characteristics of lists

**1. Ordered**

Lists maintain the order of their elements.

If a list is created as:

```python
components = ["Navbar", "Button", "Modal"]
```

the elements remain in that order until an operation changes their positions or modifies the collection.

**2. Mutable**

Lists can be modified after creation.

Elements can be replaced, added, inserted and removed.

**3. Allow duplicate values**

A list can contain the same value more than once.

```python
components = ["Button", "Navbar", "Button"]
```

**4. Allow different data types**

A single list can contain strings, integers, floating-point numbers, Booleans and other objects.

**5. Support indexing and slicing**

Individual elements and ranges of elements can be accessed using their positions.

**6. Can contain other collections**

A list can contain other lists, making nested structures possible.

---

## 3.2 List creation and initialization

Lists are created using square brackets.

```python
# Create an empty list.
components = []

# Create a list containing initial values.
registered_components = ["Button", "Navbar", "Modal"]
```

Lists can also be populated progressively as a program executes.

For example, a component registry might begin empty and receive components as they are registered.

The important idea is that a list represents a collection, not a single value.

---

## 3.3 Indexing and positions

Python uses zero-based indexing.

The first element has index `0`, not index `1`.

Consider:

```python
components = ["Navbar", "Button", "Modal", "Dropdown"]
```

| Element | Index |
|---|---:|
| Navbar | 0 |
| Button | 1 |
| Modal | 2 |
| Dropdown | 3 |

Accessing an element:

```python
# Retrieve the first element.
print(components[0])

# Retrieve the third element.
print(components[2])
```

Negative indexing is also supported.

- `components[-1]` accesses the last element.
- `components[-2]` accesses the second-to-last element.

### Why indexing matters

Indexing allows a program to retrieve or modify a particular element without needing to process the entire collection.

It is fundamental to working with ordered data.

---

## 3.4 List length

The built-in `len()` function returns the number of elements in a list.

```python
components = ["Navbar", "Button", "Modal"]

print(len(components))
```

Output:

```text
3
```

Length is not the same as the highest index.

A list containing three elements has indices `0`, `1` and `2`, but its length is `3`.

This distinction becomes particularly important when working with indexing and list modifications.

---

# 4. List mutability

Mutability is one of the most important characteristics of lists.

An object is mutable when its state or contents can be changed after it has been created.

Consider:

```python
components = ["Navbar", "Button", "Modal"]

components[1] = "Dropdown"
```

The element at index `1` is replaced.

The resulting list is:

```python
["Navbar", "Dropdown", "Modal"]
```

The original list object has been modified.

It was not necessary to create a completely new list.

### Replacing versus adding

These are two different operations:

```python
components[1] = "Dropdown"
```

Replaces an existing element.

```python
components.append("Dropdown")
```

Adds a new element at the end.

The first operation changes the value stored at an existing position.

The second increases the number of elements in the list.

This distinction is foundational when designing programs that manage collections.

---

# 5. Adding elements to lists

Python provides several ways to add elements.

## 5.1 append()

`append()` adds one element to the end of a list.

```python
components = ["Navbar", "Button"]

components.append("Modal")
```

Result:

```python
["Navbar", "Button", "Modal"]
```

The list length increases by one.

An important detail is that `append()` adds its argument as one element.

For example:

```python
components.append(["Dropdown", "Tooltip"])
```

The new list contains a nested list as one element, rather than adding the two strings individually.

## 5.2 insert()

`insert()` adds an element at a specified index.

Syntax:

```python
list_name.insert(index, value)
```

Example:

```python
components = ["Navbar", "Button", "Modal"]

components.insert(1, "Sidebar")
```

Result:

```python
["Navbar", "Sidebar", "Button", "Modal"]
```

The existing element at index `1` was not replaced.

Instead, it and the elements after it shifted to the right.

This is an important distinction between insertion and index assignment.

---

# 6. Removing elements from lists

## 6.1 remove()

`remove()` removes the first matching value from a list.

```python
components = ["Navbar", "Button", "Modal"]

components.remove("Button")
```

Result:

```python
["Navbar", "Modal"]
```

The operation searches for the specified value.

It does not require the index of the element.

If the value does not exist, Python raises `ValueError`.

If the value occurs more than once, only the first matching occurrence is removed.

## 6.2 pop()

`pop()` removes an element using its index and returns the removed value.

```python
components = ["Navbar", "Button", "Modal"]

removed_component = components.pop(1)

print(removed_component)
print(components)
```

Output:

```text
Button
['Navbar', 'Modal']
```

This operation has two effects:

1. It removes the element from the original list.
2. It returns the removed element.

The returned value can be assigned to another variable.

This makes `pop()` useful when a program needs to remove something from a collection but still use the removed value.

## 6.3 pop() without an index

When no index is supplied, `pop()` removes the last element.

```python
components = ["Navbar", "Button", "Modal"]

removed_component = components.pop()
```

The last element, `Modal`, is removed and returned.

This behavior is useful when working with collections where the most recently added or final element should be processed first.

---

# 7. Index errors

List indexing requires a valid position.

Consider:

```python
components = ["Navbar", "Button", "Modal"]

components[3] = "Dropdown"
```

The list has three elements, so its valid positive indices are `0`, `1` and `2`.

Index `3` does not exist.

Python raises:

`IndexError`

An important distinction is that assigning to a nonexistent index does not automatically extend the list.

To add an element, use an operation such as `append()` or `insert()`.

This is useful to understand because a program must distinguish between modifying an existing position and expanding a collection.

---

# 8. Membership and occurrence counting

## 8.1 The in operator

`in` checks whether a value exists in a collection.

```python
components = ["Navbar", "Button", "Modal"]

print("Button" in components)
```

Result:

```text
True
```

The expression evaluates to a Boolean value.

## 8.2 The not in operator

`not in` checks whether a value is absent.

```python
print("Dropdown" not in components)
```

Result:

```text
True
```

These operators are particularly useful when a program needs to validate whether an element is already present before performing an operation.

## 8.3 count()

`count()` returns the number of occurrences of a particular value.

```python
components = ["Button", "Navbar", "Button", "Modal"]

button_count = components.count("Button")

print(button_count)
```

Result:

```text
2
```

This operation does not modify the list.

It only reports how many times the specified value appears.

---

# 9. Sorting and reversing

## 9.1 sort()

`sort()` rearranges the elements of a list in place.

```python
components = ["Toast", "Button", "Navbar", "Modal"]

components.sort()

print(components)
```

Result:

```python
["Button", "Modal", "Navbar", "Toast"]
```

For strings, the default sorting order is lexicographical.

`sort()` changes the original list.

It does not return a new sorted list; its return value is `None`.

This is important when assigning the result:

```python
components = components.sort()
```

That assignment would replace the variable's reference with `None`, not with the sorted list.

## 9.2 reverse()

`reverse()` reverses the current order of the list.

```python
components = ["Navbar", "Button", "Modal"]

components.reverse()
```

Result:

```python
["Modal", "Button", "Navbar"]
```

It does not alphabetically sort the elements.

It simply reverses their existing order.

### sort() versus reverse()

| sort() | reverse() |
|---|---|
| Arranges elements according to sorting order. | Reverses the current sequence. |
| Changes the original list. | Changes the original list. |
| Can sort strings alphabetically. | Does not sort values. |
| Returns `None`. | Returns `None`. |

The distinction matters when a program needs a particular ordering rather than simply the opposite of its current arrangement.

---

# 10. List slicing

Slicing allows a program to extract a range of elements from a list.

General syntax:

```python
list_name[start:stop:step]
```

- `start`: index where selection begins.
- `stop`: index where selection ends, but is excluded.
- `step`: interval between selected elements.

Consider:

```python
components = ["Navbar", "Button", "Modal", "Dropdown", "Toast"]
```

The expression:

```python
components[1:4]
```

returns:

```python
["Button", "Modal", "Dropdown"]
```

The starting index is included.

The stopping index is excluded.

This is closely related to how Python's `range()` works.

## 10.1 Omitting slice boundaries

Python allows either boundary to be omitted.

| Expression | Meaning |
|---|---|
| `components[:3]` | Start at the beginning and stop before index 3. |
| `components[2:]` | Start at index 2 and continue to the end. |
| `components[:]` | Select the entire list. |

The full slice `components[:]` creates a shallow copy of the list.

For a list containing immutable strings, modifying an element in the copied list does not modify the corresponding element in the original list.

However, shallow copying becomes more significant when nested mutable objects are involved, because the inner objects remain shared.

This distinction becomes useful when working with more complex collections.

---

# 11. Slice assignment

Slice assignment uses slicing on the left side of an assignment.

Example:

```python
components = ["Navbar", "Button", "Modal", "Toast"]

components[1:3] = ["Dropdown", "Tooltip"]
```

The selected elements are replaced.

The original list becomes:

```python
["Navbar", "Dropdown", "Tooltip", "Toast"]
```

Unlike ordinary slicing, slice assignment modifies the target list.

## 11.1 Replacing ranges with different lengths

A particularly important property of slice assignment is that the replacement can contain a different number of elements from the selected range.

For example:

```python
components = ["Navbar", "Button", "Modal", "Toast"]

components[1:3] = ["Dropdown", "Tooltip", "Checkbox"]
```

Two elements are replaced with three.

The resulting list contains five elements.

The general relationship is:

\[
\text{New length} =
\text{Old length}
-
\text{Selected elements}
+
\text{Replacement elements}
\]

If the replacement contains more elements than the selected range, the list grows.

If it contains fewer, the list shrinks.

If both contain the same number, the list length remains unchanged.

This is an important difference between slice assignment and ordinary index assignment.

---

# 12. Deleting a range with del

The `del` statement removes an element or range of elements from a list.

Example:

```python
components = ["Navbar", "Button", "Modal", "Toast", "Dropdown"]

del components[1:4]
```

The selected indices are `1`, `2` and `3`.

The resulting list is:

```python
["Navbar", "Dropdown"]
```

The removed elements are not returned.

The remaining elements shift to close the gap.

Unlike slice assignment, `del` does not insert replacement values.

---

# 13. Nested lists

Lists can contain other lists.

This creates a nested data structure.

Example:

```python
interface_layout = [
    ["Header", "Navigation", "Search"],
    ["Sidebar", "Main Content", "Inspector"],
    ["Footer", "Status Bar", "Actions"]
]
```

The outer list contains three inner lists.

Each inner list represents a section of the interface.

## 13.1 Accessing nested elements

The expression:

```python
interface_layout[1]
```

accesses the second inner list.

The expression:

```python
interface_layout[1][1]
```

accesses the second element inside that inner list.

The first index selects the inner collection.

The second index selects an element inside it.

## 13.2 Modifying nested elements

Because the inner collections are also lists, their elements can be modified.

```python
interface_layout[1][1] = "Dashboard"
```

This replaces `Main Content` with `Dashboard`.

The outer list remains intact, and the other elements are unaffected.

Nested lists are useful when data naturally belongs to groups, rows, sections or other hierarchical arrangements.

---

# 14. Engineering applications of lists

Lists are not just a beginner-level Python feature. They are used throughout engineering because real systems frequently need to store and manipulate collections of information.

The following applications connect the concepts studied in this lab to the engineering fields being pursued.

## 14.1 Front-end engineering

Front-end applications frequently work with collections of interface elements.

Examples include:

- Navigation links.
- Menu items.
- Form fields.
- Reusable components.
- UI states.
- Lists of notifications.
- Search results.
- Rendered content.

A component registry can be represented as a list:

```python
components = ["Navbar", "Button", "Modal", "Toast"]
```

A front-end system may add or remove elements depending on the application state.

Nested lists can also represent grouped interface structures, such as rows of components in a layout.

Understanding indexing, slicing, insertion and removal provides a foundation for working with dynamic interface data.

## 14.2 Back-end engineering

Back-end services frequently receive, process and return collections of information.

Examples include:

- Request records.
- Validation errors.
- API response items.
- Processing queues.
- User-provided values.
- Service operations.
- Results from database queries.

A service might collect validation errors in a list:

```python
validation_errors = []

validation_errors.append("Missing email")
validation_errors.append("Invalid password")
```

The service can then inspect the collection, count its elements or return the errors as part of a response.

Lists provide a straightforward way to accumulate and process information.

## 14.3 AI engineering

AI applications often manage ordered collections of information.

Examples include:

- Agent execution steps.
- Tool registries.
- Conversation messages.
- Processing stages.
- Model outputs.
- Retrieved context.
- Validation results.
- Task queues.

An AI agent may maintain a collection of available tools:

```python
available_tools = [
    "web_search",
    "file_reader",
    "code_executor"
]
```

The application may add tools, remove unavailable tools or inspect the registry before execution.

Lists are also useful for maintaining ordered execution traces and processing intermediate results.

The experiments involving the agent-tool registry illustrated this kind of application.

## 14.4 Machine-learning engineering

Machine-learning workflows involve collections of data at almost every stage.

Examples include:

- Feature values.
- Labels.
- Predictions.
- Evaluation results.
- Experiment records.
- Training examples.
- Preprocessing outputs.

A small collection of feature values might be represented as:

```python
feature_values = [0.82, 0.45, 0.91, 0.67]
```

A program can iterate over, inspect, transform and organize these values.

Lists are useful foundational structures, although larger numerical workloads often use specialized structures such as NumPy arrays and tensors.

Understanding Python lists first provides a basis for understanding these more specialized data representations.

## 14.5 Systems engineering

Systems-oriented programs frequently maintain collections of resources and operational information.

Examples include:

- Running processes.
- Available services.
- System checks.
- Dependencies.
- Configuration entries.
- Resource inventories.
- Monitoring results.

A system utility could maintain a list of services to inspect:

```python
services = [
    "database",
    "authentication",
    "application_server"
]
```

The program can add a service, remove a service that is no longer relevant, or inspect the collection before carrying out an operation.

Lists are useful whenever a system needs an ordered and modifiable collection.

---

# 15. Independent challenge — Design-system component registry

The lab concluded with an independent implementation challenge.

The purpose was to move beyond isolated experiments and determine whether the concepts could be combined into a complete program without AI-generated solution code.

## 15.1 Challenge scenario

A design system maintains a registry of reusable interface components.

The registry needs to support adding, inserting, removing, checking, counting, reorganizing and grouping components.

The task was to implement this registry using Python lists.

## 15.2 Required functionality

The program had to:

1. Create a list containing at least six initial components.
2. Display the original registry and its length.
3. Append a new component.
4. Insert another component at a specified position.
5. Remove a component by value.
6. Use `pop()` to remove and capture a component at a specified index.
7. Check whether a particular component exists.
8. Count the occurrences of a component.
9. Sort the registry alphabetically.
10. Reverse the registry.
11. Use slicing to create a separate selection.
12. Use slice assignment with a replacement containing a different number of elements.
13. Delete a selected range.
14. Create a nested list representing three interface sections and modify an element inside one of them.

## 15.3 Learner's implementation

The submitted implementation began with six components:

```python
INITIAL_INTERFACE_COMPONENTS = [
    "Navbar", "Tabs", "Button",
    "Dropdown", "Modal", "Toast"
]
```

It then applied the required operations.

The implementation used:

- `append()` to add Tooltip.
- `insert()` to position Sidebar.
- `remove()` to remove Modal.
- `pop()` to remove Navbar.
- `in` to check for Breadcrumbs.
- `count()` to count Toast.
- `sort()` and `reverse()` to reorganize the registry.
- Slicing to select input components.
- Slice assignment to replace the selected values.
- `del` to remove a range.
- Nested lists to organize component groups.

The implementation demonstrated a clear understanding of how different list operations can be combined in one program.

### Nested registry implementation

The learner created the following structure:

```python
GROUPED_REGISTRY = [
    ["Navbar", "Sidebar", "Tabs"],
    ["Button", "Forms", "Dropdown"],
    ["Modal", "Toast", "Tooltip"]
]
```

The second group was accessed and modified:

```python
GROUPED_REGISTRY[1][1] = "Checkbox"
```

This correctly replaced Forms with Checkbox in the second inner list.

## 15.4 Assessment of the original submission

The submission was assessed against the fourteen challenge requirements.

| Requirement | Result |
|---|---|
| Six initial components | Demonstrated |
| Display registry and length | Demonstrated |
| Append | Demonstrated |
| Insert | Demonstrated |
| Remove by value | Demonstrated |
| Capture `pop()` return value | Incomplete |
| Membership check | Demonstrated |
| Count occurrences | Demonstrated |
| Sort | Demonstrated |
| Reverse | Demonstrated |
| Create sliced selection | Demonstrated |
| Unequal-length slice assignment | Incomplete |
| Delete a range | Demonstrated |
| Nested lists and modification | Demonstrated |

**Assessment: 12/14 requirements demonstrated.**

The two incomplete requirements were specific implementation details.

### Gap 1: Capturing pop()

The submitted code used:

```python
INITIAL_INTERFACE_COMPONENTS.pop(0)
```

This correctly removed the first element.

However, the returned value was not stored.

The challenge specifically required capturing the removed component.

A complete implementation would use:

```python
removed_component = interface_components.pop(0)
```

The returned value can then be displayed or used elsewhere.

### Gap 2: Unequal-length slice assignment

The submitted code used:

```python
INPUT_COMPONENTS[:] = ["Forms", "Checkbox"]
```

This was valid slice assignment.

However, the number of replacement elements was the same as the number of selected elements.

The challenge specifically required demonstrating a replacement with a different number of elements.

The important distinction is that the learner understood and used slice assignment, but did not demonstrate its ability to change list length in this challenge.

## 15.5 Improved submission

The improved implementation preserved the learner's original design-system scenario and overall approach.

It addressed the two incomplete requirements.

**Capturing the removed element:**

```python
removed_component = interface_components.pop(0)

print(f"Component removed with pop(): {removed_component}")
```

**Changing list length through slice assignment:**

```python
input_components[0:1] = ["TextField", "Checkbox"]
```

One selected element is replaced by two.

This increases the selection's length by one.

Other improvements included:

- Lowercase variable names for mutable collections.
- More descriptive variable names.
- Clearer output messages.
- Consistent comments.
- More explicit reporting of list lengths.

### Naming convention observation

The original submission used uppercase names such as:

```python
INITIAL_INTERFACE_COMPONENTS
```

Python convention generally reserves uppercase names for constants.

Since the registry is modified throughout the program, a lowercase name such as:

```python
interface_components
```

better communicates that the collection is mutable program state.

This is a naming and readability improvement, not a Python syntax requirement.

## 15.6 Expected solution

The independent expected solution was designed to demonstrate a complete implementation of the challenge.

It follows the same design-system scenario but makes its own decisions about the component registry and operations.

It demonstrates:

- Initializing the registry.
- Adding and inserting components.
- Removing and capturing values.
- Checking membership.
- Counting occurrences.
- Sorting and reversing.
- Extracting a slice.
- Performing unequal-length slice assignment.
- Deleting a range.
- Creating and modifying nested lists.

The expected solution is not simply a copy of the improved submission.

The distinction is important:

| File | Purpose |
|---|---|
| `dt_lists.py` | The learner's exact original submission. |
| `dt_lists_improved.py` | The reviewed version of the learner's implementation, with justified corrections and improvements. |
| `dt_lists_expected.py` | An independent reference implementation demonstrating a complete solution. |

All three files serve different learning purposes and should remain separate.

## 15.7 What the challenge demonstrated

The original submission showed that the learner could independently combine most of the list operations into a coherent program.

The two gaps were not fundamental misunderstandings of lists.

They were specific omissions:

- Not retaining a returned value from `pop()`.
- Not using a replacement range of a different length.

The improved implementation addresses those omissions.

The expected implementation provides another way to approach the same problem.

The most important outcome is the increasing ability to independently structure a program around a real engineering scenario.

---

# 16. Common mistakes and important distinctions

The following distinctions are worth retaining beyond this lab.

| Concept | Correct understanding |
|---|---|
| Index assignment | Replaces the value at an existing position. |
| `append()` | Adds an element to the end. |
| `insert()` | Adds an element at a specified position. |
| `remove()` | Removes the first matching value. |
| `pop(index)` | Removes and returns an element at an index. |
| `pop()` | Removes and returns the final element. |
| `sort()` | Sorts the existing list in place. |
| `reverse()` | Reverses the existing order in place. |
| Slicing | Extracts a new list containing selected elements. |
| Slice assignment | Replaces a selected range in the target list. |
| `del` | Removes selected elements from the target list. |
| Nested indexing | Accesses elements inside inner collections. |

### Additional mechanics to remember

- List indices begin at zero.
- A list's length is the number of elements, not its highest index.
- Invalid index assignment raises `IndexError`.
- `remove()` raises `ValueError` when the requested value is absent.
- `sort()` and `reverse()` modify the original list and return `None`.
- `pop()` returns the removed element.
- Slice assignment can change list length.
- A shallow copy does not recursively copy nested mutable objects.

---

# 17. Lab conclusions

This lab established lists as the first foundational data structure in the Python mastery sequence.

The experiments progressed from basic list creation and indexing to more involved operations such as slice assignment, deletion and nested-list modification.

The independent challenge then required these concepts to be combined into a complete design-system component registry.

The learner demonstrated twelve of the fourteen challenge requirements in the original submission. The two remaining requirements were addressed in the improved implementation.

Several important foundations were established:

1. Lists are ordered collections.
2. Lists are mutable.
3. Elements can be accessed and modified by index.
4. Adding, inserting, replacing and removing are distinct operations.
5. List methods can modify the original collection.
6. Slicing selects ranges using an inclusive start and exclusive stop.
7. Slice assignment can change the size of a list.
8. Nested lists allow related information to be grouped.
9. Lists are useful in a wide range of engineering applications.

The next stage is not about abandoning lists. It is about understanding when another data structure offers different characteristics and advantages.

---

# 18. Next lab — Tuples

The next data structure in the sequence is **tuples**.

Tuples are ordered collections, like lists, but they are immutable.

This makes them a natural next topic because they allow a direct comparison between two related sequence types.

The next lab will investigate:

- Tuple creation and initialization.
- Tuple indexing.
- Tuple length.
- Tuple immutability.
- Tuple packing and unpacking.
- Returning multiple values from functions.
- Tuple slicing.
- Tuple concatenation.
- Membership checks.
- Appropriate engineering applications.

The earlier tuple experiments introduced during the initial combined data-structures session will be carried forward as prior work and integrated into the tuple lab's progression. They will not be falsely recorded as list experiments.

The tuple lab will have its own primary experiment file, independent challenge, original submission, improved solution, expected solution and README.

---

# 19. Lab file inventory

The completed Lists lab should contain:

| File | Description |
|---|---|
| `dt_lists_labs.py` | Primary experiment file containing the 21 list experiments. |
| `dt_lists.py` | Original independent challenge submission. |
| `dt_lists_improved.py` | Reviewed and improved implementation. |
| `dt_lists_expected.py` | Independent expected implementation. |
| `README.md` | Comprehensive documentation of the lab. |

The original experiment sections and original challenge submission must remain unchanged.

The improved and expected files are separate learning references.

---

# Final status

**Lab 08 — Lists**

- 21 experiments completed.
- Independent challenge completed.
- Original submission reviewed.
- Improved implementation prepared.
- Expected implementation prepared.
- Comprehensive documentation completed.

