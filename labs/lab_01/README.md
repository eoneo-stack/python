# Lab 01 — System Health Monitor

**Status:** Completed  
**Language:** Python  
**Level:** Beginner  
**Dependencies:** Python Standard Library

## Objective

Build a simple command-line utility that retrieves basic system information, monitors disk capacity and assesses storage health.

The lab introduces fundamental Python programming concepts through a practical systems-engineering exercise.

## Functionality

The program can:

- Identify the operating system.
- Retrieve total, used and available disk space.
- Convert storage measurements from bytes to gigabytes.
- Calculate disk utilization percentage.
- Assess storage health using defined thresholds.

## Health Assessment Rules

| Disk utilization | Health status |
|---|---|
| Below 85% | Healthy |
| 85% to below 95% | Warning |
| 95% or above | Critical |

## Python Concepts Practised

- Importing standard-library modules (`platform`, `shutil`).
- Variables and data types.
- Functions and parameters.
- Return statements.
- Tuples and tuple unpacking.
- Arithmetic operations and exponentiation.
- Conditional statements (`if`, `elif`, `else`).
- Calling functions and passing arguments.
- Code documentation using comments and docstrings.
- Debugging and tracing incorrect results.

## Implementation

The program uses five functions:

| Function | Responsibility |
|---|---|
| `get_system_info()` | Retrieves operating system information. |
| `get_disk_info()` | Retrieves disk capacity measurements. |
| `bytes_to_gb()` | Converts bytes into gigabytes. |
| `calculate_disk_usage_percentage()` | Calculates disk utilization. |
| `check_storage_health()` | Determines disk health status. |

## Verification

The program was executed successfully on Windows.

The C: drive returned approximately:

- Total capacity: 111.68 GB
- Used space: 111.08 GB
- Available space: 0.60 GB
- Disk utilization: 99.47%
- Health assessment: **Critical**

The health assessment was verified against the defined thresholds.

## Key Learning

A program can execute without producing an error and still return an incorrect result.

During implementation, the health-check function initially received the available-storage percentage instead of the disk-utilization percentage. Tracing the values passed between functions revealed the problem.

This reinforced the importance of understanding function inputs, variable meaning and data flow when debugging.

## Deliverable

`system_health_monitor.py`

A working Python command-line utility demonstrating fundamental programming concepts through a systems-monitoring exercise.
