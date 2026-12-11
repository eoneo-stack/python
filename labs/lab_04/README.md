# Python Lab 04 — Error Handling

## 1. Introduction

Error handling is an essential part of writing reliable software.

Programs operate on data, interact with users, communicate with external systems, access resources and perform calculations. During these operations, unexpected situations can occur.

A user may provide invalid input. A file may not exist. A network connection may fail. A calculation may involve division by zero. A program may receive data in an unexpected format.

A program that cannot anticipate or respond appropriately to these situations is fragile.

**Error handling is the practice of anticipating, detecting, responding to and managing errors and exceptional situations during program execution.**

In Python, this is primarily achieved through exceptions and exception-handling mechanisms.

The objective is not simply to prevent programs from crashing. It is to make software behave predictably when things go wrong, communicate meaningful information, recover when possible and preserve the integrity of the system.

---

## 2. Understanding Errors and Exceptions

Before exploring error handling, it is important to distinguish errors, exceptions and the situations that produce them.

### 2.1 What is an error?

An error is a problem in a program that prevents it from behaving as intended.

Errors can arise from different sources:

- Incorrect Python syntax.
- Invalid operations.
- Unexpected input.
- Missing resources.
- Incorrect assumptions in program logic.
- Failures in external systems.

### 2.2 What is an exception?

An exception is an object representing an exceptional condition encountered during program execution.

Python raises an exception when it encounters certain operations it cannot complete normally.

For example:

```python
# CODE PURPOSE: Demonstrate a ZeroDivisionError.

# Store a numerical value.
numerator = 10

# Store zero as the divisor.
denominator = 0

# Attempt a division that Python cannot perform.
result = numerator / denominator
```

Python raises:

`ZeroDivisionError: division by zero`

An exception interrupts the normal execution flow unless it is handled.

### 2.3 Syntax Errors versus Runtime Exceptions

These are two different situations.

**Syntax errors**

These occur when Python cannot interpret the structure of the code.

Example:

```python
if device_status == "online"
    print("Device is online.")
```

The missing colon makes the code syntactically invalid.

Python detects this while parsing the program, before normal execution begins.

**Runtime exceptions**

These occur when Python understands the code but encounters a problem while executing it.

Example:

```python
result = 10 / 0
```

The syntax is valid, but the operation raises a `ZeroDivisionError`.

| Syntax error | Runtime exception |
|---|---|
| Code structure is invalid. | Code structure is valid. |
| Detected during parsing. | Occurs during execution. |
| Program cannot begin normal execution of the invalid code. | Program execution is interrupted at the failing operation. |
| Example: missing colon. | Example: division by zero. |

A `SyntaxError` is also represented by an exception class in Python, but understanding the distinction in when it occurs is important for debugging.

---

## 3. Understanding Python Exceptions

Python has a built-in hierarchy of exception classes.

These classes represent different categories of problems.

Some important built-in exceptions include:

| Exception | Meaning | Example |
|---|---|---|
| `ZeroDivisionError` | Division by zero. | `10 / 0` |
| `TypeError` | An operation receives an incompatible type. | `25 + "John"` |
| `ValueError` | A value has an inappropriate form or value for an operation. | `int("network")` |
| `KeyError` | A requested dictionary key does not exist. | `device["ip_address"]` |
| `IndexError` | A sequence index is outside the available range. | Accessing a missing list position. |
| `FileNotFoundError` | A requested file cannot be found. | Opening a missing file. |
| `NameError` | A name cannot be found in the current scope. | Using an undefined variable. |
| `AttributeError` | An object does not have the requested attribute. | Calling a nonexistent method. |
| `ImportError` | An import operation cannot be completed. | Importing an unavailable module. |

### 3.1 Exception inheritance

Python exceptions are organised into an inheritance hierarchy.

A simplified representation is:

```text
BaseException
│
├── Exception
│   │
│   ├── ArithmeticError
│   │   └── ZeroDivisionError
│   │
│   ├── LookupError
│   │   ├── IndexError
│   │   └── KeyError
│   │
│   ├── TypeError
│   ├── ValueError
│   ├── OSError
│   │   └── FileNotFoundError
│   └── ImportError
│
├── KeyboardInterrupt
└── SystemExit
```

This is a simplified hierarchy, not an exhaustive listing.

**Inheritance** allows a class to receive behaviour and characteristics from another class.

For exceptions, this means that a more specific exception can also be caught by a handler for one of its parent classes.

For example, `ZeroDivisionError` inherits from `ArithmeticError`, which inherits from `Exception`.

This relationship explains why:

```python
except Exception:
```

can catch a `ZeroDivisionError` or `ValueError`.

However, `KeyboardInterrupt` and `SystemExit` inherit directly from `BaseException`, not `Exception`.

---

## 4. The Exception-Handling Mechanism

The central mechanism for handling exceptions in Python is the `try/except` structure.

### 4.1 `try`

The `try` block contains code that may produce an exception.

```python
try:
    result = 10 / 0
```

Python attempts to execute the statements inside this block.

### 4.2 `except`

The `except` block defines what Python should do when a matching exception occurs.

```python
try:
    result = 10 / 0

except ZeroDivisionError:
    print("Division by zero is not allowed.")
```

When Python encounters the exception:

1. Normal execution of the `try` block stops.
2. Python looks for a matching `except` handler.
3. The matching handler executes.
4. Execution continues after the exception-handling structure, provided the exception has been handled.

### Mental model: The emergency response system

Think of a program as a facility performing normal operations.

- `try` represents an operation being attempted.
- An exception represents an unexpected incident.
- `except` represents the response team assigned to that particular incident.
- Execution after the handler represents normal operations resuming.

The objective is not to pretend the incident never happened. It is to respond appropriately and allow the system to continue where possible.

---

## 5. Handling Different Exceptions

### 5.1 Specific exception handlers

Different problems may require different responses.

Python allows multiple `except` blocks:

```python
try:
    result = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero.")

except TypeError:
    print("Incompatible data types.")
```

Python checks the handlers in order and executes the first matching one.

More specific handlers should generally appear before broader handlers.

### 5.2 Handling multiple exceptions with one handler

When different exceptions require the same response, they can be grouped:

```python
try:
    result = 10 / 0

except (ZeroDivisionError, TypeError):
    print("The operation could not be completed.")
```

The tuple groups exception classes together.

Use separate handlers when the responses should differ. Use a combined handler when the response is identical.

### 5.3 Accessing exception information with `as`

An exception is an object. We can access that object using `as`.

```python
try:
    result = 10 / 0

except ZeroDivisionError as error:
    print("Exception type:", type(error).__name__)
    print("Exception message:", error)
```

Important concepts:

- `error` is a variable referring to the exception object.
- `type(error)` retrieves its class.
- `type(error).__name__` retrieves the class name.
- `error` provides the exception's message when converted to a string.

This is useful for diagnostics, logging and communicating meaningful error information.

---

## 6. The Complete `try` Structure

Python provides three additional blocks that complement `try/except`: `else` and `finally`.

### 6.1 `else`

The `else` block executes only when the `try` block completes without raising an exception.

```python
try:
    result = 20 / 4

except ZeroDivisionError:
    print("Cannot divide by zero.")

else:
    print("Calculation successful:", result)
```

If the division succeeds, `else` executes.

If an exception occurs and is handled, `else` is skipped.

**Mental model:** `else` represents the successful completion path.

### 6.2 `finally`

The `finally` block executes whether or not an exception occurs.

```python
try:
    result = 30 / 0

except ZeroDivisionError:
    print("Division failed.")

finally:
    print("Finalisation process executed.")
```

It is particularly useful for cleanup operations.

Examples include:

- Releasing resources.
- Closing connections.
- Performing final cleanup.
- Restoring a system to an expected state.

A `finally` block normally executes even when an exception is not handled, although forced process termination or interpreter shutdown can prevent it.

### 6.3 Combining all four blocks

The general structure is:

```python
try:
    # Attempt an operation.

except SomeException:
    # Respond to a matching exception.

else:
    # Execute when the try block succeeds.

finally:
    # Execute during finalisation.
```

### Mental model: Four stages of an operation

| Block | Responsibility |
|---|---|
| `try` | Attempt the operation. |
| `except` | Respond if an expected problem occurs. |
| `else` | Handle successful completion. |
| `finally` | Perform finalisation and cleanup. |

Remember: `else` is conditional on success; `finally` is not.

---

## 7. Raising Exceptions

So far, we have allowed Python to raise exceptions when an operation fails.

However, developers can deliberately raise exceptions themselves.

The `raise` statement is used for this.

### 7.1 Raising a built-in exception

```python
customer_age = -5

if customer_age < 0:
    raise ValueError("Age cannot be negative.")
```

Here, the developer has defined a condition that makes the supplied value unacceptable.

Python raises the exception when the condition is met.

This is useful for:

- Input validation.
- Enforcing business rules.
- Rejecting invalid configurations.
- Protecting application assumptions.

**Important distinction:** An exception does not always mean Python encountered an unexpected technical failure. Developers can deliberately use exceptions to enforce rules.

### 7.2 Raising and catching an exception

An exception raised by a developer can also be handled:

```python
try:
    network_port = 70000

    if network_port < 0 or network_port > 65535:
        raise ValueError("Invalid network port.")

except ValueError as error:
    print("Validation error:", error)
```

Raising an exception and handling an exception are separate operations.

One produces the exceptional condition; the other defines how the program responds.

### 7.3 Re-raising an exception

Inside an `except` block, a bare `raise` can re-raise the currently handled exception.

```python
try:
    result = 10 / 0

except ZeroDivisionError:
    print("The calculation failed.")
    raise
```

This allows code to perform some local action, such as recording or reporting the problem, before passing the original exception to another handler.

A bare `raise` preserves the original exception and its traceback.

This differs from:

```python
raise ValueError("A new error occurred.")
```

which raises a new exception.

---

## 8. Exception Propagation

Exception propagation describes how an exception travels through the program when it is not handled where it occurs.

Consider a function:

```python
def calculate_ratio():
    return 100 / 0
```

The exception occurs inside the function.

If the function does not handle it, Python passes the exception to the code that called the function.

The caller can handle it:

```python
try:
    calculate_ratio()

except ZeroDivisionError:
    print("The calculation failed in the function.")
```

### Mental model: Passing responsibility upwards

Imagine a chain of responsibility:

```text
Main program
    │
    ▼
Function A
    │
    ▼
Function B
    │
    ▼
Calculation
    │
    ▼
Exception occurs
    │
    ▼
Function B does not handle it
    │
    ▼
Function A does not handle it
    │
    ▼
Main program handles it
```

The exception travels backwards through the calling chain until a matching handler is found.

If no matching handler is found, Python reports an unhandled exception and the program normally terminates.

**Engineering principle:** A function does not necessarily need to handle every exception it encounters. It can allow the calling code to take responsibility when that is more appropriate.

---

## 9. Preventing Exceptions Rather Than Handling Them

Error handling is not exclusively about catching exceptions.

Sometimes we can avoid a predictable exception by checking conditions before performing an operation.

### 9.1 Dictionary access and `KeyError`

Consider:

```python
device = {
    "name": "Router",
    "online": True
}
```

Direct access:

```python
device["ip_address"]
```

Raises `KeyError` if the key does not exist.

An alternative is the dictionary `.get()` method:

```python
device.get("ip_address")
```

When the key is missing, `.get()` returns `None` by default.

We can also provide a fallback:

```python
device.get("ip_address", "IP address unavailable")
```

### 9.2 Membership checking

Python's `in` operator can check whether a dictionary contains a particular key:

```python
if "ip_address" in device:
    print(device["ip_address"])
else:
    print("No IP address configured.")
```

### Comparison

| Approach | Behaviour when key is missing |
|---|---|
| `device["ip_address"]` | Raises `KeyError`. |
| `device.get("ip_address")` | Returns `None`. |
| `device.get("ip_address", "Unavailable")` | Returns the supplied fallback. |
| `"ip_address" in device` | Returns `False`. |

### Important distinction

`.get()` is not an exception handler.

It is a dictionary method that provides a safer way to retrieve potentially missing values.

The broader concept is **defensive programming**: anticipating situations that could cause problems and designing code to handle them safely before an exception becomes necessary.

### Mental model: Prevention versus recovery

Think about two approaches to a problem:

- Prevention: Check whether the required condition exists before proceeding.
- Recovery: Attempt the operation, catch the exception if it fails, and respond appropriately.

Good software uses both strategies.

---

## 10. Handling Exceptions During Real Operations

Exceptions are not limited to mathematical calculations or variable types. They can occur when programs interact with external resources.

Our experiment used file access to demonstrate this.

Example:

```python
try:
    with open("missing_device_config.txt", "r", encoding="utf-8") as configuration_reader:
        configuration_contents = configuration_reader.read()

except FileNotFoundError as error:
    print("File access error:", error)
```

Important concepts encountered:

- `open()` is a built-in function for opening files.
- `"r"` specifies read mode.
- `encoding="utf-8"` explicitly specifies the character encoding.
- `with` uses a context manager to manage the opened resource.
- `as` assigns the file object to a variable.
- `.read()` retrieves the file's contents.
- `FileNotFoundError` handles the situation where the requested file cannot be found.

We did not explore file handling comprehensively. It will have its own dedicated lab.

The important lesson here is that exception handling becomes particularly valuable when interacting with resources and systems that may not always be available.

---

## 11. Custom Exceptions

Python provides many built-in exceptions, but applications sometimes need more specific error categories.

Developers can create their own exception classes.

These are called **custom exceptions** or **user-defined exceptions**.

Example:

```python
class InvalidDeviceStatusError(Exception):

    def __init__(self, status_value):
        super().__init__(f"Unsupported device status: {status_value}")
```

The class inherits from Python's built-in `Exception` class.

This makes it a valid exception type that can be raised and caught.

We can then use it:

```python
def validate_device_status(status_value):

    accepted_statuses = ["online", "offline", "maintenance"]

    if status_value not in accepted_statuses:
        raise InvalidDeviceStatusError(status_value)
```

And handle it:

```python
try:
    validate_device_status("sleeping")

except InvalidDeviceStatusError as error:
    print("Device validation error:", error)
```

### Important concepts

- `class` defines a new class.
- Inheritance allows a class to receive behaviour from a parent class.
- `Exception` is the parent class from which ordinary custom exceptions should generally inherit.
- `__init__()` initialises a newly created object.
- `self` refers to the current object.
- `super()` provides access to the parent class.
- `super().__init__()` initialises the parent exception with our message.

### Why custom exceptions matter

In a larger application, we may want to distinguish between:

- `InvalidDeviceStatusError`
- `InvalidConfigurationError`
- `DeviceConnectionError`
- `AuthenticationError`

These names communicate application-specific problems more clearly and allow different problems to be handled differently.

---

## 12. Exception-Handling Best Practices

Understanding the syntax is only part of the subject. Writing reliable exception-handling code also requires good judgement.

### 12.1 Prefer specific exception handlers

Prefer:

```python
except ValueError:
    print("Invalid input.")
```

When appropriate, avoid unnecessarily broad handlers:

```python
except Exception:
    print("Something went wrong.")
```

Specific handlers make it easier to understand what failed and respond appropriately.

### 12.2 Understand broad exception handling

`except Exception` catches many ordinary exceptions.

It can be useful at application boundaries, where unexpected failures need to be logged or reported.

However, using it indiscriminately can hide the nature of problems and make debugging difficult.

### 12.3 Avoid silently swallowing exceptions

Consider:

```python
try:
    result = int("unavailable")

except ValueError:
    pass

print("Data processing completed.")
```

The program prints:

`Data processing completed.`

But the conversion failed.

The `pass` statement intentionally does nothing.

This can make a program appear successful when important operations have actually failed.

If an exception is caught, there should be a deliberate reason:

- Handle it.
- Log it.
- Recover from it.
- Report it.
- Re-raise it when another part of the application should handle it.

### 12.4 Catch exceptions at the appropriate level

Not every function needs to handle every possible exception.

Sometimes it is better to allow an exception to propagate to the calling code, where more information is available to decide what to do.

### 12.5 Use meaningful exception messages

Prefer:

`Unsupported device status: sleeping`

Over:

`Error occurred.`

Meaningful messages make debugging and system monitoring easier.

### 12.6 Avoid using exceptions for ordinary control flow

Exceptions are intended for exceptional situations.

Where a straightforward condition check can handle an expected situation, it may be clearer to use an `if` statement or a suitable method such as `.get()`.

---

## 13. Mental Models — Connecting Everything

The following mental models bring the different concepts together.

### Mental Model 1: The lifecycle of an exception

```text
An operation is attempted
        │
        ▼
Does it succeed?
   │           │
  YES          NO
   │           │
   ▼           ▼
Continue    Exception raised
normally        │
                ▼
         Is there a matching
         exception handler?
            │         │
           YES        NO
            │         │
            ▼         ▼
        Handler    Propagation
        executes      │
            │         ▼
            │    Search calling
            │    functions
            │         │
            ▼         ▼
        Continue   Handler found?
                   │       │
                  YES      NO
                   │       │
                   ▼       ▼
                Handle   Unhandled
                error    exception
```

This is the foundation of exception handling.

### Mental Model 2: The four ways of dealing with problems

| Strategy | Meaning | Python mechanism |
|---|---|---|
| Prevention | Avoid a predictable problem before it occurs. | Conditions, membership checks, `.get()` |
| Detection | Recognise that an operation has failed. | Exceptions |
| Handling | Respond to the problem. | `except` |
| Escalation | Pass responsibility to another part of the program. | Propagation and `raise` |

Reliable software needs all four.

### Mental Model 3: The responsibility chain

Think of a large application as a collection of functions and components.

Each component performs a responsibility. When something goes wrong, the component can:

1. Handle the problem locally.
2. Perform a local action and re-raise the exception.
3. Allow the exception to propagate to its caller.

The right decision depends on which component has enough information to respond appropriately.

### Mental Model 4: Successful operation versus exceptional operation

```text
                try
                 │
          Operation attempted
                 │
          ┌──────┴──────┐
          │             │
       Success        Failure
          │             │
        else          except
          │             │
          └──────┬──────┘
                 │
              finally
                 │
             Continue
```

`finally` is the finalisation stage, not another success or failure handler.

---

## 14. Concepts and Terminology Reference

| Term | Definition |
|---|---|
| Error | A problem that prevents a program from behaving as intended. |
| Exception | An object representing an exceptional condition. |
| Traceback | A report showing the sequence of calls leading to an exception. |
| Exception handling | Managing exceptional conditions during program execution. |
| `try` | Defines code that may raise an exception. |
| `except` | Defines how a matching exception is handled. |
| `else` | Executes when the `try` block completes without an exception. |
| `finally` | Executes during finalisation whether or not an exception occurs. |
| `raise` | Deliberately raises an exception or re-raises an active exception. |
| Propagation | Movement of an unhandled exception through the calling chain. |
| Re-raising | Passing an already caught exception onward. |
| Inheritance | A mechanism through which a class receives behaviour from another class. |
| Custom exception | An application-specific exception class. |
| Defensive programming | Designing software to anticipate and safely handle potential problems. |
| Context manager | An object that manages setup and cleanup around a block of code. |
| `None` | A special Python value representing the absence of a value. |
| `pass` | A statement that performs no operation. |
| `ValueError` | An exception for an inappropriate value. |
| `TypeError` | An exception for an inappropriate type or unsupported operation. |
| `KeyError` | An exception raised when a dictionary key is missing. |
| `FileNotFoundError` | An exception raised when a requested file cannot be found. |

---

## 15. What We Explored in This Lab

The following practical experiments were completed.

| Experiment | Concept |
|---|---|
| 01 | Unhandled `ZeroDivisionError` |
| 02 | Unhandled `KeyError` |
| 03 | Unhandled `TypeError` |
| 04 | Handling `ZeroDivisionError` with `try/except` |
| 05 | What happens when the wrong exception type is caught |
| 06 | Multiple `except` blocks |
| 07 | Handling multiple exceptions in one `except` block |
| 08 | Accessing exception information with `as` |
| 09 | Using `else` when an operation succeeds |
| 10 | How `else` behaves when an exception occurs |
| 11 | Using `finally` |
| 12 | Raising an exception using `raise` |
| 13 | Raising and catching a deliberately generated exception |
| 14 | Catching a broad exception using `Exception` |
| 15 | Exception propagation through functions |
| 16 | Re-raising an exception |
| 17 | Preventing `KeyError` with `.get()` and membership checking |
| 18 | Handling `FileNotFoundError` during file access |
| 19 | Defining and handling custom exceptions |
| 20A | Catching a specific exception |
| 20B | Understanding broad exception handling |
| 20C | The danger of silently ignoring exceptions with `pass` |

**Additional concept understood:** Syntax errors versus runtime exceptions. This was discussed conceptually rather than treated as a practical experiment.

---

## 16. Other Concepts to Consider

This lab establishes a strong foundation, but Python's exception-handling capabilities extend further.

These are topics worth revisiting in future learning:

### Exception chaining

Understanding how one exception can be raised while preserving the original exception that caused it.

Relevant syntax:

- `raise ... from ...`
- `raise ... from None`

### Exception groups and `except*`

Handling multiple exceptions together, particularly when concurrent or asynchronous operations produce several failures.

### Assertions

Using `assert` to test assumptions and detect conditions that should never occur during normal execution.

### Logging and exception reporting

Using Python's `logging` module to record errors, tracebacks and diagnostic information instead of relying entirely on `print()`.

### Resource management

Understanding how context managers and cleanup mechanisms help ensure that resources are released even when exceptions occur.

### Asynchronous exception handling

Understanding how exceptions behave in asynchronous functions and tasks.

### More exception hierarchy exploration

Exploring additional built-in exception classes and their inheritance relationships.

These are not requirements for completing this foundational lab. They are directions for deeper exploration.

---

## 17. Final Takeaway

Error handling is not simply about writing `try` and `except` around code.

It is about understanding how programs behave when operations fail and designing appropriate responses.

A reliable program should be able to:

1. Anticipate situations that could cause problems.
2. Prevent predictable failures where possible.
3. Recognise exceptions when they occur.
4. Handle known problems appropriately.
5. Pass unresolved problems to the appropriate part of the application.
6. Communicate useful diagnostic information.
7. Preserve system integrity and clean up resources.

The most important shift in understanding is this:

**Writing software is not only about defining what should happen when everything works. It is also about deliberately designing what should happen when things don't.**

That is the foundation of reliable software engineering.

---

*Python Lab 04 — Error Handling*  
*Language: Python*  
*Focus: Exceptions, exception handling, defensive programming and reliable execution.*
