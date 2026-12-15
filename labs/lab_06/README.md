

# Python Loops — Fundamentals Lab

## 1. Overview

Loops are fundamental programming constructs that allow instructions to execute repeatedly without requiring the same code to be written multiple times.

They provide a controlled way to process collections of data, perform repetitive operations, monitor changing conditions, execute sequences of operations, and automate tasks.

In Python, looping is primarily implemented through two constructs:

- `for` loops
- `while` loops

Although both support repetition, they control execution differently.

A `for` loop iterates over items supplied by an iterable, while a `while` loop continues executing as long as a specified condition remains true.

Understanding loops is essential for building software that processes information, performs repeated operations, monitors systems, handles data pipelines, and executes computational workloads.

**Lab focus:** Introduction to loop fundamentals, iteration, repetition, loop conditions, nested loops, and execution control.

**Language:** Python

**Level:** Fundamentals / Introductory

**Main lab file:** `loops.py`

**Hands-on challenge file:** `loops_hands_on.py`

---

## 2. Learning Objectives

The lab establishes practical understanding of:

- The purpose of loops in programming.
- Repetition and iteration.
- The anatomy and execution of a `for` loop.
- The use of `range()` to generate sequences of values.
- Iterating directly over existing collections.
- Iterating over individual characters in strings.
- Combining loops with conditional statements.
- Tracking iterations using counters.
- Accumulating values through repeated operations.
- Understanding nested loops.
- Controlling loop execution using `break` and `continue`.
- Understanding the anatomy and execution of a `while` loop.
- Using conditions to determine when a `while` loop starts and terminates.
- Comparing `for` and `while` loops.
- Understanding the `else` clause associated with loops.
- Understanding how loop control behaves inside nested loops.
- Applying loop concepts to a practical engineering problem.
- Translating a problem description into a complete Python program independently.

---

## 3. Understanding Loops

### 3.1 What is a loop?

A loop is a programming construct that repeatedly executes a block of instructions.

Without loops, repetitive operations would require repeatedly writing the same instructions.

For example, printing a message five times without a loop:

```python
print("System operational.")
print("System operational.")
print("System operational.")
print("System operational.")
print("System operational.")
```

Using a loop:

```python
for repetition in range(5):
    print("System operational.")
```

Both approaches produce the same output, but the loop provides a more scalable and maintainable way to express repetition.

The number of repetitions can also be changed without rewriting the instruction.

### 3.2 Iteration

An iteration is one complete execution of a loop's body.

If a loop executes five times, it has performed five iterations.

A loop may execute:

- Zero times, if its entry condition is false.
- Once.
- Multiple times.
- Indefinitely, if no terminating condition is reached.

### 3.3 Loop body

The loop body is the block of instructions that executes during each iteration.

Python uses indentation to identify the instructions belonging to a loop.

```python
for device in ["Router", "Switch", "Firewall"]:
    print(device)
```

The indented `print()` instruction belongs to the loop body.

---

## 4. Types of Loops in Python

Python has two fundamental loop constructs.

### 4.1 The `for` loop

A `for` loop iterates over items supplied by an iterable.

An iterable is an object capable of supplying its elements one at a time.

Examples include:

- Lists
- Tuples
- Strings
- Dictionaries
- Sets
- Ranges

Basic syntax:

```python
for variable in iterable:
    # Instructions to execute during each iteration
```

Execution process:

1. Python obtains the next item from the iterable.
2. The item is assigned to the loop variable.
3. The loop body executes.
4. Python obtains the next item.
5. The process continues until no more items are available.

Example:

```python
network_devices = ["Router", "Switch", "Firewall"]

for device in network_devices:
    print(device)
```

The loop processes each device individually.

The variable `device` receives the current item during each iteration.

**Important:** The loop variable is an ordinary variable name. It does not have to be called `device`. Descriptive names make code easier to understand.

### 4.2 Using `range()` with `for` loops

`range()` supplies a sequence of integers that a `for` loop can iterate over.

It is particularly useful when a known number of repetitions is required.

Three common forms:

**One argument:**

```python
for number in range(5):
    print(number)
```

Produces:

`0, 1, 2, 3, 4`

**Two arguments:**

```python
for number in range(2, 7):
    print(number)
```

Produces:

`2, 3, 4, 5, 6`

**Three arguments:**

```python
for number in range(2, 11, 2):
    print(number)
```

Produces:

`2, 4, 6, 8, 10`

The general syntax is:

```python
range(start, stop, step)
```

- `start`: The starting value.
- `stop`: The stopping boundary, which is excluded.
- `step`: The amount by which the sequence changes.

The `start` and `step` arguments are optional.

### 4.3 Iterating directly over collections

A `for` loop does not always require `range()`.

It can retrieve items directly from an iterable.

```python
network_devices = ["Router", "Switch", "Firewall"]

for device in network_devices:
    print(device)
```

The list supplies the values.

This is useful when processing existing data rather than generating a sequence of numbers.

### 4.4 Iterating over strings

Strings are also iterable.

A `for` loop can retrieve individual characters from a string.

```python
network_name = "MAKERERE"

for character in network_name:
    print(character)
```

Each character is supplied individually.

Iteration includes letters, numbers, spaces, and special characters contained in the string.

### 4.5 The `while` loop

A `while` loop repeatedly executes a block of instructions as long as its specified condition remains true.

Unlike a `for` loop, which obtains items from an iterable, a `while` loop uses a Boolean condition to determine whether another iteration should occur.

Basic syntax:

```python
while condition:
    # Instructions to execute while the condition is true
```

Execution process:

1. Python evaluates the condition.
2. If the condition is `True`, the loop body executes.
3. Python returns to evaluate the condition again.
4. If it remains `True`, another iteration begins.
5. If it becomes `False`, the loop terminates.

Example:

```python
connection_attempts = 0

while connection_attempts < 5:
    connection_attempts = connection_attempts + 1
    print(connection_attempts)
```

The loop continues until the counter reaches five.

**Important characteristics:**

- A `while` loop can execute zero times if its initial condition is false.
- Its condition is evaluated before every iteration.
- Something must eventually make the condition false if the loop is expected to terminate naturally.
- Failure to update the relevant state can produce an infinite loop.

### 4.6 User-controlled `while` loops

A `while` loop can also depend on external input.

```python
monitoring_command = "start"

while monitoring_command != "stop":
    monitoring_command = input("Enter command: ")
    print(f"Command received: {monitoring_command}")

print("Monitoring session ended.")
```

The loop continues until the user enters `stop`.

This demonstrates that loop termination does not have to depend on a numerical counter. It can depend on changing application state or external input.

---

## 5. Controlling Loop Execution

Loops can be combined with other programming constructs to control which instructions execute and when repetition should stop.

### 5.1 Conditional statements inside loops

A conditional statement can determine whether particular instructions should execute during an iteration.

```python
network_inventory = ["Router", "Switch", "Firewall", "Router"]

for device in network_inventory:
    if device == "Router":
        print("Router found.")
```

The loop still processes every item.

The `if` statement determines which items satisfy the condition and therefore trigger the message.

**Distinction:**

- The loop controls repetition.
- The conditional statement controls whether a particular block of instructions executes.

### 5.2 Counters

A counter tracks how many times an operation has occurred.

```python
completed_tasks = 0

for task_number in range(5):
    completed_tasks = completed_tasks + 1

print(completed_tasks)
```

A counter is usually initialized before the loop and updated during each iteration.

The initial value depends on what is being counted.

For counting completed iterations, zero is a natural starting point because no iterations have occurred yet.

### 5.3 Accumulators

An accumulator stores a progressively calculated result.

Unlike a counter, which typically increases by a fixed amount, an accumulator combines values obtained during successive iterations.

```python
traffic_measurements = [120, 250, 180, 300, 150]

total_traffic = 0

for measurement in traffic_measurements:
    total_traffic = total_traffic + measurement

print(total_traffic)
```

The accumulator retains the previous total and adds the current measurement.

The final result is displayed after the loop finishes.

**Counter versus accumulator:**

| Counter | Accumulator |
|---|---|
| Tracks occurrences or iterations. | Tracks a cumulative result. |
| Commonly increases by one. | Increases or changes based on processed values. |
| Example: completed tasks. | Example: total network traffic. |

### 5.4 Nested loops

A nested loop is a loop placed inside another loop.

The outer loop controls one sequence of operations, while the inner loop executes within each outer iteration.

```python
network_devices = ["Router", "Switch", "Firewall"]
network_interfaces = ["Ethernet", "Wireless"]

for device in network_devices:
    for interface in network_interfaces:
        print(device, interface)
```

Execution behaviour:

1. The outer loop selects the first device.
2. The inner loop processes all available interfaces.
3. The inner loop finishes.
4. The outer loop selects the next device.
5. The inner loop starts again.
6. The process continues until the outer loop finishes.

With three outer iterations and two inner iterations per outer iteration, the inner loop executes six times in total.

Nested loops are useful when operations involve combinations of items or multiple levels of repetition.

### 5.5 The `break` statement

`break` immediately terminates the loop in which it is executed.

```python
network_status = ["Online", "Online", "Offline", "Online"]

for status in network_status:
    print(status)

    if status == "Offline":
        break
```

Once the condition is satisfied, the loop stops.

The remaining items are not processed.

**Important:** `break` terminates the entire current loop, not merely the current iteration.

### 5.6 The `continue` statement

`continue` skips the remaining instructions in the current iteration and moves to the next iteration.

```python
device_statuses = ["Online", "Offline", "Online"]

for status in device_statuses:
    if status == "Offline":
        continue

    print("Device available.")
```

When the status is `Offline`, the `print()` instruction is skipped.

The loop itself continues processing subsequent items.

**`break` versus `continue`:**

| Statement | Behaviour |
|---|---|
| `break` | Terminates the current loop. |
| `continue` | Skips the remaining instructions in the current iteration. |

### 5.7 The `else` clause in loops

Python allows an `else` clause to be attached to a `for` or `while` loop.

Unlike an `else` attached to an `if` statement, loop `else` is associated with how the loop terminates.

The `else` block executes when the loop completes normally, without encountering `break`.

Example:

```python
network_devices = ["Router", "Switch", "Firewall"]
target_device = "Firewall"

for device in network_devices:
    if device == target_device:
        print("Device found.")
        break

else:
    print("Device not found.")
```

There are two possible outcomes:

**Target found:**

- The condition becomes true.
- `break` terminates the loop.
- The `else` block does not execute.

**Target not found:**

- The loop processes every item.
- No `break` occurs.
- The loop finishes normally.
- The `else` block executes.

The loop's `else` is particularly useful for search operations where a distinction is needed between successful discovery and an unsuccessful search.

A normal `print()` placed after a loop does not provide this distinction because it executes after either type of termination.

---

## 6. Understanding the Difference Between `for` and `while`

Both constructs perform repetition, but their execution mechanisms differ.

| Characteristic | `for` loop | `while` loop |
|---|---|---|
| Primary control | Items supplied by an iterable. | A Boolean condition. |
| Typical use | Processing collections and sequences. | Repeating while a condition remains true. |
| Iteration | Retrieves the next item automatically. | Rechecks the condition before each iteration. |
| Counter | Not always required. | Often used when a numerical stopping condition is needed. |
| Termination | Iterable is exhausted or loop is interrupted. | Condition becomes false or loop is interrupted. |
| Zero iterations | Possible with an empty iterable. | Possible when the initial condition is false. |

### Choosing the appropriate loop

Use a `for` loop when:

- Processing every item in a collection.
- Iterating over a known sequence.
- Performing a fixed number of repetitions.
- Processing records, files, measurements, or other iterable data.

Use a `while` loop when:

- Repetition depends on a changing condition.
- Waiting for a particular state.
- Monitoring a process.
- Repeating an operation until a target condition is satisfied.
- Accepting input until a termination command is provided.

Both can sometimes solve the same problem. The choice depends on the nature of the repetition and the clearest way to express its stopping behaviour.

---

## 7. Why Loops Matter in Engineering

Loops are not merely programming conveniences. They are fundamental to automation, data processing, monitoring, computation, and system orchestration.

Engineering systems frequently deal with multiple devices, records, requests, measurements, model inputs, files, and repeated operations.

Loops provide the mechanism for processing these operations systematically.

### 7.1 AI Engineering

AI engineering involves building software systems that interact with models, process inputs, execute tools, evaluate outputs, and coordinate repeated operations.

Loops are important in:

**Batch processing:** Processing multiple prompts, documents, or inputs without writing separate instructions for each item.

**Agent execution:** Repeatedly executing an agent's reasoning and tool-use cycle until a completion condition is reached.

**Evaluation:** Running test cases against an AI system and collecting results.

**Tool orchestration:** Processing multiple tool calls or tasks in sequence.

Example — Processing multiple prompts:

```python
prompts = [
    "Explain network routing.",
    "Explain database indexing.",
    "Explain API authentication."
]

for prompt in prompts:
    response = model.generate(prompt)
    print(response)
```

The loop processes each prompt using the same model operation.

Example — Agent execution cycle:

```python
agent_status = "running"

while agent_status != "completed":
    observation = observe_environment()
    decision = agent_reason(observation)
    result = execute_action(decision)

    if result["task_complete"]:
        agent_status = "completed"
```

The loop provides repeated execution of the agent's operational cycle until the completion condition is satisfied.

The actual implementation of an agent may involve additional components such as state management, tool interfaces, error handling, and model interactions. The loop provides the repetition mechanism around those components.

### 7.2 Systems Engineering

Systems engineering involves developing, integrating, monitoring, and maintaining interconnected systems.

Loops are useful for:

**System monitoring:** Repeatedly checking system health and operational status.

**Resource monitoring:** Collecting CPU, memory, storage, and network measurements.

**Device inspection:** Checking multiple network devices or infrastructure components.

**Automated maintenance:** Performing repeated checks and operations across system resources.

Example — Monitoring multiple system resources:

```python
system_resources = ["CPU", "Memory", "Disk", "Network"]

for resource in system_resources:
    measurement = collect_resource_usage(resource)
    print(f"{resource}: {measurement}")
```

The loop applies the same monitoring operation to multiple resources.

Example — Continuous health monitoring:

```python
system_status = "operational"

while system_status == "operational":
    health_report = check_system_health()

    if not health_report["healthy"]:
        system_status = "maintenance_required"
```

The loop continues monitoring while the system remains operational.

### 7.3 Backend Engineering

Backend engineering involves server-side logic, APIs, databases, authentication, request processing, and application services.

Loops are useful for:

**Batch operations:** Processing multiple records in one operation.

**Request processing:** Handling multiple incoming tasks.

**Data validation:** Checking multiple fields or records.

**Background jobs:** Repeatedly processing queued tasks.

**Notification delivery:** Sending notifications to multiple recipients.

Example — Processing queued jobs:

```python
pending_jobs = get_pending_jobs()

for job in pending_jobs:
    process_job(job)
```

Each job is passed through the same processing operation.

Example — Processing a task queue:

```python
while queue_has_tasks():
    task = get_next_task()

    if task is not None:
        execute_task(task)
```

The loop continues while tasks remain available.

Real backend systems typically require additional considerations such as concurrency, retry policies, queue acknowledgement, and failure handling. The examples illustrate the underlying loop behaviour.

### 7.4 Data Engineering

Data engineering involves collecting, transforming, validating, moving, and storing data.

Loops are especially important in repetitive data processing operations.

Applications include:

**Data ingestion:** Processing records from incoming sources.

**Data transformation:** Applying consistent transformations to multiple records.

**Data validation:** Checking records for missing or invalid values.

**ETL pipelines:** Processing extracted data before loading it into a destination.

**File processing:** Handling multiple files in a data pipeline.

Example — Processing records:

```python
customer_records = [
    {"name": "John", "age": 25},
    {"name": "Mary", "age": 31},
    {"name": "Peter", "age": 28}
]

for record in customer_records:
    validate_record(record)
    transform_record(record)
```

The same validation and transformation operations are applied to every record.

Example — Processing multiple files:

```python
data_files = ["sales.csv", "customers.csv", "inventory.csv"]

for file_name in data_files:
    extracted_data = extract_data(file_name)
    transformed_data = transform_data(extracted_data)
    load_data(transformed_data)
```

The loop provides a repeatable processing sequence for each file.

### 7.5 Machine Learning Engineering

Machine learning engineering involves preparing datasets, training models, evaluating performance, managing experiments, and deploying machine learning systems.

Loops are fundamental to many of these operations.

Applications include:

**Training iterations:** Repeating model training operations across epochs.

**Batch processing:** Feeding groups of samples into a model.

**Hyperparameter experiments:** Evaluating different model configurations.

**Model evaluation:** Running predictions against multiple test samples.

**Metric collection:** Aggregating results across training or evaluation runs.

Example — Training across epochs:

```python
epochs = 10

for epoch in range(epochs):
    training_loss = train_one_epoch()
    print(f"Epoch {epoch + 1}: Loss = {training_loss}")
```

The loop executes the training operation repeatedly, once for each epoch.

Example — Model evaluation:

```python
test_samples = load_test_dataset()
correct_predictions = 0

for sample in test_samples:
    prediction = model.predict(sample["input"])

    if prediction == sample["expected"]:
        correct_predictions = correct_predictions + 1
```

The loop evaluates each sample and accumulates the number of correct predictions.

These examples demonstrate the role of loops in model workflows. Actual training and evaluation systems may use specialized frameworks and vectorized operations rather than ordinary Python loops for performance.

---

## 8. Completed Experiments

All experiments are maintained as separate, additive sections in `loops.py`.

| Experiment | Topic | Practical focus |
|---|---|---|
| 01 | Introduction to loops | Repetition and basic `for` loop execution. |
| 02 | Tracking loop execution | Understanding loop variables and counters. |
| 03 | Iterating over sequences | Processing list elements directly. |
| 04 | Iterating over strings | Processing individual characters. |
| 05 | Loops with conditions | Filtering items using `if`. |
| 06 | Accumulation using loops | Calculating cumulative totals. |
| 07 | Nested loops | Understanding outer and inner loop execution. |
| 08 | `break` statement | Terminating a loop when a condition is met. |
| 09 | `continue` statement | Skipping the remaining instructions in an iteration. |
| 10 | `while` loop | Condition-controlled repetition. |
| 11 | `while` loop with a condition | Updating application state to terminate a loop. |
| 12 | `while` loop with user input | Using external input to control repetition. |
| 13 | `for` versus `while` | Comparing the two fundamental loop constructs. |
| 14 | Loop `else` clause | Observing execution after normal loop completion. |
| 15 | Loop `else` with `break` | Distinguishing successful searches from unsuccessful searches. |
| 16 | Loop control in nested loops | Understanding how `break` affects an inner loop. |

### Practical understanding established

The experiments establish the following execution principles:

- A loop repeatedly executes its body.
- Each complete execution is an iteration.
- A `for` loop retrieves values from an iterable.
- A `while` loop depends on a condition evaluated before each iteration.
- A loop variable receives the current value supplied by the iterable.
- A counter tracks occurrences, while an accumulator stores cumulative results.
- An inner loop completes its iterations before the outer loop advances.
- `break` terminates the current loop.
- `continue` skips the remaining instructions in the current iteration.
- Loop `else` executes when the loop finishes without encountering `break`.
- In nested loops, `break` affects the loop in which it is placed.

---

## 9. Hands-On Challenge 01 — Network Operations Audit

### 9.1 Challenge objective

Build a command-line Network Operations Audit program that processes a collection of network devices, performs operational checks, responds to different check outcomes, and produces an audit report.

The challenge brings together the loop concepts covered throughout this lab.

It requires the application of repetition, iteration, nested loops, conditions, counters, accumulators, `break`, `continue`, loop `else`, and user-controlled repetition in one practical program.

**Challenge file:** `loops_hands_on.py`

**Challenge level:** Fundamentals — Applied Practice

### 9.2 Scenario

A network operations team needs a simple tool for auditing a collection of network devices.

The system has several devices that must be inspected.

Each device has a name and an operational status. Devices that are online can undergo a series of checks, while offline devices must be recorded as unavailable.

For each online device, the operator performs three checks:

1. Connectivity
2. Traffic
3. Signal

The operator provides the result of each check.

The audit must respond differently depending on the result entered.

- `pass`: The check was successful.
- `fail`: The check was unsuccessful.
- `skip`: Stop checking the current device and move to the next device.
- `critical`: Interrupt the entire audit immediately.

The application must also allow the operator to run another audit session or stop the program.

### 9.3 Initial network data

The application must contain at least five network devices.

Each device must have:

- A device name.
- An operational status.

Example data:

```python
network_data = {
    "network_devices": [
        {"name": "modem", "status": "online"},
        {"name": "gateway", "status": "online"},
        {"name": "hub", "status": "offline"},
        {"name": "repeater", "status": "online"},
        {"name": "bridge", "status": "offline"}
    ]
}
```

This structure uses a dictionary containing a list of dictionaries.

The outer dictionary groups the network information under one key. The list stores multiple devices, while each device dictionary stores its own properties.

The example provides the initial data structure for the challenge.

### 9.4 Functional requirements

#### Requirement 1 — Process the device collection

Use a `for` loop to process the devices in the network data.

The application must inspect devices individually.

#### Requirement 2 — Handle offline devices

Before performing operational checks, inspect the device's status.

If a device is offline:

- Record it as an offline device.
- Display an appropriate message.
- Skip its remaining inspection operations.
- Continue processing the next device.

An offline device must not undergo connectivity, traffic, or signal checks.

#### Requirement 3 — Inspect online devices

If a device is online:

- Record it as an inspected device.
- Display an appropriate message.
- Begin its operational checks.

Each online device must undergo three checks:

- Connectivity
- Traffic
- Signal

#### Requirement 4 — Use nested loops

Use a nested loop structure.

The outer loop processes devices.

The inner loop processes the three checks associated with each online device.

The inner loop must complete its work before the outer loop moves to the next device, unless a control statement interrupts it.

#### Requirement 5 — Handle operator input

For every check, request an operator result.

The accepted values are:

| Input | Meaning |
|---|---|
| `pass` | The check succeeded. |
| `fail` | The check failed. |
| `skip` | Stop the remaining checks for the current device. |
| `critical` | Interrupt the entire audit. |

The application must reject invalid input and request a valid result again.

An invalid response must not accidentally advance the application to the next check.

#### Requirement 6 — Implement `pass`

When the operator enters `pass`:

- Increase the successful-check counter.
- Increase the total completed-check counter.
- Continue with the next check for the same device.

#### Requirement 7 — Implement `fail`

When the operator enters `fail`:

- Increase the failed-check counter.
- Increase the total completed-check counter.
- Continue with the next check for the same device.

A failed check must not automatically interrupt the audit.

#### Requirement 8 — Implement `skip`

When the operator enters `skip`:

- Stop performing checks on the current device.
- Do not perform its remaining checks.
- Continue with the next device in the outer loop.

The `skip` operation must not terminate the entire audit.

#### Requirement 9 — Implement `critical`

When the operator enters `critical`:

- Mark the audit as interrupted.
- Stop the remaining checks for the current device.
- Stop processing the remaining devices.
- Proceed to generate the audit report.

A critical result must interrupt the entire audit, not merely the current device.

#### Requirement 10 — Track audit statistics

The application must maintain counters for:

- Devices successfully inspected.
- Offline devices.
- Total completed checks.
- Successful checks.
- Failed checks.

Calculate the inspection success rate using:

\[
\text{Inspection Success Rate}
=
\frac{\text{Devices Inspected}}{\text{Devices Processed}}
\times 100
\]

The rate should be handled safely when no devices have been processed.

For this challenge, an online device counts as inspected once it enters inspection, even if a later critical result interrupts its remaining checks.

Inspection success and operational check results are separate measurements.

#### Requirement 11 — Report audit completion

Use the loop `else` clause to distinguish between:

- An audit that processes all devices normally.
- An audit interrupted by a critical condition.

The report must display the audit status.

#### Requirement 12 — Support repeated audit sessions

Use a `while` loop to allow the operator to run another audit session.

After displaying the report, ask whether another audit should be performed.

If the operator chooses to continue, start a fresh audit session with fresh counters.

If the operator chooses to stop, terminate the application.

### 9.5 Expected output and behaviour

The exact values depend on the operator's inputs.

However, a completed audit should produce a report containing information similar to:

```text
========== NETWORK AUDIT REPORT ==========

Devices processed: 5
Devices successfully inspected: 3
Offline devices: 2

Checks performed: 6
Successful checks: 4
Failed checks: 2

Inspection success rate: 60.0%

Audit status: Completed normally.
```

The example illustrates the report structure. The actual results must be calculated from the audit session rather than hardcoded.

### 9.6 Constraints

The challenge is designed around the concepts covered in the fundamentals lab.

The implementation must:

- Use `for` loops.
- Use `while` loops.
- Use nested loops.
- Use conditional statements.
- Use counters and accumulators.
- Use `break`.
- Use `continue`.
- Use loop `else`.
- Use user input.
- Use the supplied dictionary and list structure.

Do not use:

- Functions defined with `def`.
- Classes.
- External libraries.
- `enumerate()`.
- List comprehensions.
- Generator expressions.
- Other advanced constructs that have not been covered.

The purpose is to apply the concepts already studied, not to introduce additional Python features.

---

## 10. Expected Implementation — Network Operations Audit

The following implementation demonstrates one complete solution to the challenge.

It is provided as a reference implementation for studying the relationship between the requirements and the Python code.

The independent challenge file remains a separate exercise: `loops_hands_on.py`.

```python
# CODE PURPOSE: Audit network devices, perform three checks per device, handle interruptions, and report inspection results.

# Store the network inventory in a dictionary containing a list of device dictionaries.
network_data = {
    "network_devices": [
        {"name": "modem", "status": "online"},
        {"name": "gateway", "status": "online"},
        {"name": "hub", "status": "offline"},
        {"name": "repeater", "status": "online"},
        {"name": "bridge", "status": "offline"}
    ]
}

# Repeat the audit process until the operator chooses to stop.
while True:

    # Initialize the number of online devices admitted to inspection.
    devices_inspected = 0

    # Initialize the number of devices that are offline.
    offline_devices = 0

    # Initialize the total number of completed operational checks.
    total_checks = 0

    # Initialize the number of successful operational checks.
    successful_checks = 0

    # Initialize the number of failed operational checks.
    failed_checks = 0

    # Track whether a critical result interrupts the current audit.
    audit_interrupted = False

    # Display the beginning of a new audit session.
    print("\n========== NETWORK AUDIT STARTED ==========")

    # Process each network device in the inventory.
    for device in network_data["network_devices"]:

        # Retrieve the current device name.
        device_name = device["name"]

        # Retrieve the current device status.
        device_status = device["status"]

        # Track whether the current device's remaining checks were skipped.
        device_skipped = False

        # Display the device currently being inspected.
        print(f"\nInspecting {device_name}...")

        # Check whether the current device is offline.
        if device_status == "offline":

            # Increase the offline-device counter.
            offline_devices += 1

            # Inform the operator that the device is unavailable.
            print(f"{device_name} is offline. Inspection failed.")

            # Skip the remaining instructions for this device and move to the next one.
            continue

        # Count an online device as admitted to inspection.
        devices_inspected += 1

        # Inform the operator that the device is online.
        print(f"{device_name} is online. Proceeding with checks.")

        # Define the three operational checks required for each online device.
        device_checks = ["connectivity", "traffic", "signal"]

        # Process each operational check for the current device.
        for check_name in device_checks:

            # Repeat input collection until the operator provides an accepted value.
            while True:

                # Request the result of the current operational check.
                check_result = input(
                    f"Enter {check_name} result for {device_name} (pass/fail/skip/critical): "
                ).lower()

                # Check whether the entered result is one of the accepted values.
                if check_result in ["pass", "fail", "skip", "critical"]:

                    # Exit the input-validation loop when the result is valid.
                    break

                # Inform the operator that the entered value is invalid.
                print("Invalid input. Enter pass, fail, skip, or critical.")

            # Check whether the operator reported a critical condition.
            if check_result == "critical":

                # Mark the current audit as interrupted.
                audit_interrupted = True

                # Inform the operator that a critical condition was detected.
                print(f"Critical condition detected on {device_name}.")

                # Stop the remaining checks for the current device.
                break

            # Check whether the operator wants to skip the remaining checks for this device.
            elif check_result == "skip":

                # Mark the current device as having skipped checks.
                device_skipped = True

                # Inform the operator that the remaining checks will not be performed.
                print(f"Remaining checks for {device_name} skipped.")

                # Exit the inner check loop without terminating the outer device loop.
                break

            # Check whether the current operational check passed.
            elif check_result == "pass":

                # Increase the successful-check counter.
                successful_checks += 1

                # Increase the total completed-check counter.
                total_checks += 1

                # Display the successful check result.
                print(f"{check_name} check passed.")

            # Check whether the current operational check failed.
            elif check_result == "fail":

                # Increase the failed-check counter.
                failed_checks += 1

                # Increase the total completed-check counter.
                total_checks += 1

                # Display the failed check result.
                print(f"{check_name} check failed.")

        # Check whether a critical condition interrupted the audit.
        if audit_interrupted:

            # Exit the outer device loop because the entire audit must stop.
            break

        # Check whether the current device had its remaining checks skipped.
        if device_skipped:

            # Inform the operator that the device inspection ended early.
            print(f"{device_name} inspection ended early.")

        # Handle a device whose checks were not skipped or interrupted.
        else:

            # Inform the operator that the device inspection is complete.
            print(f"{device_name} inspection completed.")

    # Execute this block only if the outer device loop completes without break.
    else:

        # Report that every device in the inventory was processed.
        print("\nAll devices have been processed.")

    # Calculate the number of devices reached by the audit.
    total_devices_processed = devices_inspected + offline_devices

    # Prevent division by zero when no devices have been processed.
    if total_devices_processed > 0:

        # Calculate the percentage of processed devices admitted to inspection.
        inspection_success_rate = (devices_inspected / total_devices_processed) * 100

    # Handle an audit in which no devices were processed.
    else:

        # Set the inspection success rate to zero.
        inspection_success_rate = 0

    # Display the audit report heading.
    print("\n========== NETWORK AUDIT REPORT ==========")

    # Display the number of devices reached by the audit.
    print(f"Devices processed: {total_devices_processed}")

    # Display the number of online devices admitted to inspection.
    print(f"Devices successfully inspected: {devices_inspected}")

    # Display the number of offline devices.
    print(f"Offline devices: {offline_devices}")

    # Display the total number of completed operational checks.
    print(f"Checks performed: {total_checks}")

    # Display the number of successful operational checks.
    print(f"Successful checks: {successful_checks}")

    # Display the number of failed operational checks.
    print(f"Failed checks: {failed_checks}")

    # Display the calculated inspection success rate to one decimal place.
    print(f"Inspection success rate: {inspection_success_rate:.1f}%")

    # Check whether the audit was interrupted by a critical condition.
    if audit_interrupted:

        # Report that the audit did not complete normally.
        print("Audit status: Interrupted by critical condition.")

    # Handle an audit that was not interrupted.
    else:

        # Report that the audit completed normally.
        print("Audit status: Completed normally.")

    # Ask the operator whether another audit session should begin.
    audit_choice = input("\nRun another audit? (yes/no): ").lower()

    # Check whether the operator has chosen to stop.
    if audit_choice != "yes":

        # Inform the operator that the application is stopping.
        print("Network monitoring tool stopped.")

        # Terminate the repeated audit sessions.
        break
```

---

## 11. Understanding the Implementation

The implementation combines several loops, conditions, variables, and control statements.

Each part contributes to the behaviour of the audit.

### 11.1 Network data structure

```python
network_data = {
    "network_devices": [
        {"name": "modem", "status": "online"},
        {"name": "gateway", "status": "online"},
        {"name": "hub", "status": "offline"},
        {"name": "repeater", "status": "online"},
        {"name": "bridge", "status": "offline"}
    ]
}
```

The network inventory is stored in a dictionary.

The dictionary contains a key named `network_devices`, whose value is a list.

Each item in that list is another dictionary representing an individual device.

This allows related information to remain grouped together.

The outer dictionary provides access to the collection:

```python
network_data["network_devices"]
```

The current device's properties can be accessed through:

```python
device["name"]
device["status"]
```

The outer `for` loop retrieves one device dictionary at a time.

### 11.2 The outer `while` loop

```python
while True:
```

This loop controls repeated audit sessions.

It allows the application to perform another audit after generating a report.

`True` keeps the loop running until a `break` statement terminates it.

This is an example of a condition-controlled loop whose termination is managed through loop control.

### 11.3 Initializing counters and state

```python
devices_inspected = 0
offline_devices = 0
total_checks = 0
successful_checks = 0
failed_checks = 0
audit_interrupted = False
```

These variables track the state of the current audit session.

The counters begin at zero because no devices or checks have been processed yet.

The `audit_interrupted` variable begins as `False` because no critical condition has been detected.

These variables are initialized inside the outer `while` loop.

Consequently, each new audit session starts with fresh statistics.

### 11.4 The outer `for` loop

```python
for device in network_data["network_devices"]:
```

This loop processes the network inventory.

During each iteration, `device` receives the next device dictionary from the list.

The loop continues until all available devices have been processed or the loop is interrupted.

### 11.5 Handling offline devices with `continue`

```python
if device_status == "offline":
    offline_devices += 1
    print(f"{device_name} is offline. Inspection failed.")
    continue
```

The condition identifies devices that are offline.

The offline counter is increased, and a message is displayed.

The `continue` statement skips the remaining instructions in the current outer-loop iteration.

This means the device does not enter the operational-check process.

The outer loop then advances to the next device.

### 11.6 The inner `for` loop

```python
device_checks = ["connectivity", "traffic", "signal"]

for check_name in device_checks:
```

The list contains the three operational checks required for an online device.

The inner loop processes these checks individually.

For each online device, the inner loop starts with connectivity, proceeds to traffic, and then proceeds to signal.

The inner loop operates inside the outer device loop.

This creates the nested-loop structure:

- Outer loop: processes devices.
- Inner loop: processes checks for the current device.

### 11.7 Input validation using `while`

```python
while True:
    check_result = input(
        f"Enter {check_name} result for {device_name} (pass/fail/skip/critical): "
    ).lower()

    if check_result in ["pass", "fail", "skip", "critical"]:
        break

    print("Invalid input. Enter pass, fail, skip, or critical.")
```

This `while` loop ensures that the operator enters an accepted result.

If the input is valid, `break` terminates the validation loop.

If the input is invalid, the loop repeats and requests another value.

This is a practical example of using a `while` loop when repetition depends on user input.

It also demonstrates that a `break` statement only terminates the loop in which it is placed.

The `break` here exits the input-validation loop. It does not terminate the device loop or the entire audit.

### 11.8 Handling `pass` and `fail`

```python
elif check_result == "pass":
    successful_checks += 1
    total_checks += 1
```

A successful result increases both the successful-check counter and the total completed-check counter.

The failed-check branch performs a similar operation:

```python
elif check_result == "fail":
    failed_checks += 1
    total_checks += 1
```

This separates successful checks from failed checks while maintaining the total number of completed checks.

The audit continues to the next check after either result.

### 11.9 Understanding `skip` in nested loops

```python
elif check_result == "skip":
    device_skipped = True
    print(f"Remaining checks for {device_name} skipped.")
    break
```

This `break` terminates the inner check loop.

It does not terminate the outer device loop.

After the inner loop ends, execution returns to the outer loop, which can continue processing the next device.

This is different from using `continue` inside the inner loop.

A `continue` would skip only the current check iteration and proceed to the next check.

The challenge requires all remaining checks for the current device to be skipped, so `break` is the appropriate control statement.

### 11.10 Understanding `critical` in nested loops

```python
if check_result == "critical":
    audit_interrupted = True
    print(f"Critical condition detected on {device_name}.")
    break
```

The first `break` exits the inner check loop.

However, the challenge requires the entire audit to stop.

A second check is therefore performed after the inner loop:

```python
if audit_interrupted:
    break
```

This second `break` terminates the outer device loop.

The two `break` statements operate at different loop levels:

- The first terminates the inner loop.
- The second terminates the outer loop.

The `audit_interrupted` variable carries information from the inner loop to the outer loop.

### 11.11 The outer loop `else`

```python
for device in network_data["network_devices"]:
    ...
else:
    print("\nAll devices have been processed.")
```

The `else` block executes only when the outer `for` loop completes normally.

If a critical condition causes `break` to terminate the outer loop, the `else` block does not execute.

This provides a direct way to distinguish normal completion from interruption.

### 11.12 Calculating the inspection success rate

```python
total_devices_processed = devices_inspected + offline_devices
```

This calculates how many devices were reached by the audit.

The inspection rate is then calculated:

```python
if total_devices_processed > 0:
    inspection_success_rate = (devices_inspected / total_devices_processed) * 100
else:
    inspection_success_rate = 0
```

The condition prevents division by zero.

The calculation measures the percentage of processed devices that were online and admitted to inspection.

It does not measure the percentage of successful operational checks.

These are separate measurements.

### 11.13 Repeating or stopping the audit

```python
audit_choice = input("\nRun another audit? (yes/no): ").lower()

if audit_choice != "yes":
    print("Network monitoring tool stopped.")
    break
```

The operator determines whether another audit session should begin.

If the response is `yes`, execution returns to the beginning of the outer `while` loop.

If the response is anything other than `yes`, `break` terminates the outer loop and the program stops.

This completes the repeated audit workflow.

---

## 12. Network Operations Audit — Execution Flow

The following flow diagram illustrates how the program moves between its loops, conditions, and control statements.

```mermaid
flowchart TD
    A([Start]) --> B[Load network inventory]
    B --> C[Start audit session]
    C --> D[Initialize counters and audit state]
    D --> E[Select next device]
    E --> F{Device online?}

    F -- No --> G[Increment offline counter]
    G --> H[Continue outer loop]

    F -- Yes --> I[Increment inspected counter]
    I --> J[Select next operational check]
    J --> K[Request operator input]
    K --> L{Input valid?}

    L -- No --> M[Display invalid input message]
    M --> K

    L -- Yes --> N{Check result}

    N -- Pass --> O[Increment successful and total checks]
    N -- Fail --> P[Increment failed and total checks]
    N -- Skip --> Q[Set device skipped flag]
    N -- Critical --> R[Set audit interrupted flag]

    O --> S{More checks?}
    P --> S

    S -- Yes --> J
    S -- No --> T[Complete device inspection]

    Q --> U[Break inner loop]
    U --> V[Continue with next device]

    R --> W[Break inner loop]
    W --> X{Audit interrupted?}
    X -- Yes --> Y[Break outer device loop]

    T --> Z{More devices?}
    V --> Z

    Z -- Yes --> E
    Z -- No --> AA[Outer loop completes normally]

    Y --> AB[Generate audit report]
    AA --> AB

    AA --> AC[Outer loop else executes]
    AC --> AB

    AB --> AD{Run another audit?}
    AD -- Yes --> C
    AD -- No --> AE([Stop])
```

### Important flow distinctions

The diagram highlights three different loop-control outcomes:

**Offline device — `continue`**

The current device is skipped, and the outer loop proceeds to the next device.

**Skip — inner-loop `break`**

The remaining checks for the current device stop, but the outer device loop continues.

**Critical — two levels of `break`**

The inner loop stops first. The interruption flag then causes the outer device loop to stop as well.

These distinctions are central to understanding loop control in nested structures.

---

## 13. Challenge Testing Scenarios

The following scenarios can be used to verify that the implementation behaves correctly.

| Scenario | Expected behaviour |
|---|---|
| Device is offline | Device is counted as offline; no checks are requested. |
| All three checks pass | Three successful checks are recorded. |
| One check fails | Failed count increases; audit continues. |
| Operator enters invalid input | Input is requested again. |
| Operator enters `skip` | Remaining checks for the current device stop; next device is processed. |
| Operator enters `critical` | Current audit stops processing devices and produces a report. |
| All devices are processed | Outer loop completes normally and its `else` executes. |
| Operator chooses another audit | A fresh audit session begins with reset counters. |
| Operator chooses to stop | Repeated audit loop terminates. |

---

## 14. Other Concepts to Consider

The introductory lab establishes the fundamental loop constructs and their behaviour. Several related topics remain suitable for separate study.

### 14.1 Intermediate loop concepts

- Loop `else` with `while` loops.
- More complex combinations of `break` and `continue`.
- Nested-loop control using `continue`.
- Practical loop patterns involving multiple conditions.
- More complex collection-processing operations.

### 14.2 Advanced loop concepts

- List comprehensions.
- Dictionary and set comprehensions.
- Generator expressions.
- Iterators and iteration protocols.
- Custom iterable objects.
- Generator functions and `yield`.
- Performance considerations in large-scale iteration.
- Vectorization and alternatives to explicit loops.

### 14.3 Related Python concepts

- Built-in iteration functions such as `enumerate()` and `zip()`.
- Dictionary iteration.
- Tuple and set iteration.
- File iteration and processing.
- Exception handling within repeated operations.

These concepts connect to loops but require additional understanding of Python's built-in functions, data structures, generators, and other language features.

They are not required to establish the fundamentals covered in this lab.

---

## 15. Engineering Considerations When Working with Loops

Correct loop behaviour is important, but engineering applications also require attention to reliability, performance, and maintainability.

**Termination:** Ensure that condition-controlled loops have an appropriate stopping mechanism.

**Efficiency:** Avoid unnecessary repeated computations inside loops, especially when processing large datasets.

**State management:** Keep track of variables that influence loop execution and application state.

**Readability:** Use meaningful loop variables and clear conditions.

**Error handling:** Consider what should happen when an operation fails during an iteration.

**Scalability:** Understand that processing large collections one item at a time may require batching, parallel processing, or specialized data-processing tools.

**Control flow:** Use `break`, `continue`, and loop `else` only when their behaviour makes the intended execution easier to understand.

---

## 16. Independent Coding Practice

The Network Operations Audit challenge is not only an exercise in combining Python syntax.

It is an opportunity to develop the ability to translate a practical problem into a working program without relying on AI-generated code.

The independent implementation should be written in:

`loops_hands_on.py`

The challenge requirements and expected behaviour provide the specification. The reference implementation and explanations provide material for understanding and reviewing the problem.

The independent attempt should be written from the first line to the last without asking an AI agent to generate or complete any part of the code.

Python documentation, tutorials, and other non-AI learning resources may be used for research.

The objective is to develop the ability to:

- Understand a problem before writing code.
- Identify the data required by an application.
- Break a problem into logical operations.
- Decide where repetition is necessary.
- Select the appropriate loop construct.
- Determine when conditions are required.
- Track application state using variables.
- Control execution using loop-control statements.
- Test program behaviour.
- Identify and correct errors independently.

The final program does not have to look identical to the reference implementation. Different valid approaches are possible, provided that the specified requirements and behaviour are satisfied.

The important outcome is the ability to produce a working solution independently.

---

## 17. Final Takeaway

Loops provide the foundation for expressing repetition in software.

The `for` loop provides a structured way to process items supplied by an iterable, while the `while` loop provides condition-controlled repetition.

Together with conditional statements, counters, accumulators, nested execution, and loop-control statements, they provide the basic mechanisms for building repetitive operations into software systems.

These mechanisms appear throughout AI engineering, systems engineering, backend development, data engineering, and machine learning.

Understanding loops is therefore not simply about learning how to repeat instructions. It is about understanding how software processes multiple items, responds to changing conditions, manages repeated operations, and controls execution.

The Network Operations Audit challenge brings these concepts together in a practical engineering scenario. The independent implementation is where the concepts move beyond recognition and become actual programming ability.

**The goal is not simply to understand code when it is presented. The goal is to become capable of producing that code independently.**

Keep experimenting, researching, testing, and building. Hopefully, this challenge drives home how loops work and builds the confidence to approach the next programming problem without depending on an AI agent to write the solution.

**Lab status:** Completed — Introductory Python Loops.

**Hands-on challenge:** Network Operations Audit — Independent implementation.

