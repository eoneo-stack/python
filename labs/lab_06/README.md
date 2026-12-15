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

**File:** `loops.py`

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

---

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

## 9. Other Concepts to Consider

The introductory lab establishes the fundamental loop constructs and their behaviour. Several related topics remain suitable for separate study.

### 9.1 Intermediate loop concepts

- Loop `else` with `while` loops.
- More complex combinations of `break` and `continue`.
- Nested-loop control using `continue`.
- Practical loop patterns involving multiple conditions.
- More complex collection-processing operations.

### 9.2 Advanced loop concepts

- List comprehensions.
- Dictionary and set comprehensions.
- Generator expressions.
- Iterators and iteration protocols.
- Custom iterable objects.
- Generator functions and `yield`.
- Performance considerations in large-scale iteration.
- Vectorization and alternatives to explicit loops.

### 9.3 Related Python concepts

- Built-in iteration functions such as `enumerate()` and `zip()`.
- Dictionary iteration.
- Tuple and set iteration.
- File iteration and processing.
- Exception handling within repeated operations.

These concepts connect to loops but require additional understanding of Python's built-in functions, data structures, generators, and other language features.

They are not required to establish the fundamentals covered in this lab.

---

## 10. Engineering Considerations When Working with Loops

Correct loop behaviour is important, but engineering applications also require attention to reliability, performance, and maintainability.

**Termination:** Ensure that condition-controlled loops have an appropriate stopping mechanism.

**Efficiency:** Avoid unnecessary repeated computations inside loops, especially when processing large datasets.

**State management:** Keep track of variables that influence loop execution and application state.

**Readability:** Use meaningful loop variables and clear conditions.

**Error handling:** Consider what should happen when an operation fails during an iteration.

**Scalability:** Understand that processing large collections one item at a time may require batching, parallel processing, or specialized data-processing tools.

**Control flow:** Use `break`, `continue`, and loop `else` only when their behaviour makes the intended execution easier to understand.

---

## 11. Final Takeaway

Loops provide the foundation for expressing repetition in software.

The `for` loop provides a structured way to process items supplied by an iterable, while the `while` loop provides condition-controlled repetition.

Together with conditional statements, counters, accumulators, nested execution, and loop-control statements, they provide the basic mechanisms for building repetitive operations into software systems.

These mechanisms appear throughout AI engineering, systems engineering, backend development, data engineering, and machine learning.

Understanding loops is therefore not simply about learning how to repeat instructions. It is about understanding how software processes multiple items, responds to changing conditions, manages repeated operations, and controls execution.

**Lab status:** Completed — Introductory Python Loops.
