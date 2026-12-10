# Python Lab 03 — Working with JSON Data

## Overview

This lab explores **JSON (JavaScript Object Notation)** and how Python works with JSON data.

JSON is a lightweight, text-based format used to represent and exchange structured data between different applications, systems, services and programming languages.

It is particularly important in software engineering because many modern systems use JSON when communicating through APIs, storing configuration information, exchanging network data and transferring information between applications.

The objective of this lab was to understand how JSON is structured, how Python converts JSON into native Python objects and back, and how to read, write, inspect and manipulate JSON data.

Rather than building a complete application, this lab focuses on understanding the underlying concepts through practical experiments.

---

## 1. Core Concepts Explored

### 1.1 Understanding JSON

**JSON — JavaScript Object Notation**

JSON is a standard format for representing structured data using text.

Despite its name, JSON is not limited to JavaScript. It is language-independent and can be used by Python, JavaScript, Java, C#, PHP and many other programming languages.

A JSON document consists of data represented using key-value pairs, arrays and supported data types.

Example:

```json
{
    "name": "Router",
    "manufacturer": "Cisco",
    "online": true,
    "ports": 4
}
```

In this example:

- `name`, `manufacturer`, `online` and `ports` are keys.
- `"Router"`, `"Cisco"`, `true` and `4` are their corresponding values.
- The curly braces represent a JSON object.

**Mental model:** Think of JSON as a common language that different software systems can use to exchange structured information.

### 1.2 JSON Data Types

JSON supports six fundamental data types:

| JSON type | Meaning | Example |
|---|---|---|
| String | Text enclosed in double quotes | `"Router"` |
| Number | Integer or decimal number | `4`, `3.14` |
| Boolean | Logical true or false | `true`, `false` |
| Null | Absence of a value | `null` |
| Object | Collection of key-value pairs | `{"name": "Router"}` |
| Array | Ordered collection of values | `["Ethernet", "Wi-Fi"]` |

These types are important because JSON has its own representation of data, which is not always written the same way as Python.

#### JSON and Python type mapping

When Python reads JSON, it converts JSON values into corresponding Python objects.

| JSON | Python |
|---|---|
| Object | `dict` |
| Array | `list` |
| String | `str` |
| Number (integer) | `int` |
| Number (decimal) | `float` |
| Boolean `true` | `True` |
| Boolean `false` | `False` |
| Null | `None` |

One important distinction: JSON uses lowercase `true`, `false` and `null`, while Python uses `True`, `False` and `None`.

### 1.3 Serialization and Deserialization

These are two of the most important concepts in working with JSON.

**Serialization** is the process of converting a Python object into JSON-formatted data.

**Deserialization** is the reverse process: converting JSON-formatted data into a Python object.

The mental model:

`Python object → JSON text → Python object`

This conversion allows Python applications to prepare data for storage or communication and later reconstruct that data.

Two important terms:

- **Encoding:** Representing data in a particular format.
- **Decoding:** Interpreting formatted data and reconstructing its contents.

In our experiments, we used Python's built-in `json` module to perform these conversions.

### 1.4 The Python `json` Module

Python provides a built-in module called `json` for working with JSON data.

It provides four particularly important functions:

| Function | Purpose |
|---|---|
| `json.dumps()` | Converts a Python object into a JSON string. |
| `json.loads()` | Converts a JSON string into a Python object. |
| `json.dump()` | Writes a Python object to a JSON file. |
| `json.load()` | Reads JSON data from a file and converts it into a Python object. |

The difference between these functions is important.

#### Working with JSON strings

- `dumps()` means dump to string.
- `loads()` means load from string.

#### Working with JSON files

- `dump()` writes JSON data to a file.
- `load()` reads JSON data from a file.

**Mental model:**

| | String | File |
|---|---|---|
| Python → JSON | `dumps()` | `dump()` |
| JSON → Python | `loads()` | `load()` |

Remember: `dumps()` and `loads()` have an **s** because they work with strings.

### 1.5 JSON Strings vs JSON Files

A JSON string and a JSON file are not the same thing.

A JSON string is JSON-formatted text held in a Python string variable.

A JSON file is a file on the storage system containing JSON-formatted text.

For example:

- `json.dumps(device_info)` produces a JSON string in memory.
- `json.dump(device_info, json_file)` writes JSON data into a file.

A conversion to a JSON string does not automatically update a file. The file must be written to separately.

### 1.6 Reading and Writing JSON Files

We explored how Python can create and read JSON files.

The process involves:

1. Opening a file.
2. Writing Python data into it using `json.dump()`.
3. Opening the file again.
4. Reading its contents using `json.load()`.

We also encountered Python's file-opening modes:

- `w` — write mode. Creates a file or replaces its existing contents.
- `r` — read mode. Opens an existing file for reading.
- `a` — append mode. Adds content to the end of a file.

We used the `with` statement when working with files. It manages the file's lifecycle and ensures that the file is properly closed after the operation.

### 1.7 Nested JSON Structures

JSON objects can contain other objects and arrays.

For example, a network device may contain general information, network settings and multiple interfaces.

```json
{
    "name": "Router",
    "network": {
        "ip_address": "192.168.1.1",
        "gateway": "192.168.1.254"
    },
    "interfaces": [
        "Ethernet",
        "Wi-Fi"
    ]
}
```

This introduces two useful concepts:

- **Nested objects:** Objects contained inside other objects.
- **Nested arrays:** Arrays contained inside objects or other arrays.

When Python converts this JSON into native objects, nested objects become dictionaries and nested arrays become lists.

**Mental model:** Think of nested JSON as a tree. Each object can contain branches, and those branches can contain further objects or collections.

This structure is useful when representing real-world data that has multiple related properties.

### 1.8 Accessing Dictionary Values and Handling Missing Keys

After deserialization, a JSON object becomes a Python dictionary.

Python dictionaries allow values to be accessed using their keys.

We explored two approaches:

**Direct access using square brackets**

`device_data["name"]`

This is useful when a key is expected to exist. If it does not exist, Python raises a `KeyError`.

**Access using `.get()`**

`device_data.get("gateway")`

This is useful when a key might not exist. It returns `None` by default instead of raising a `KeyError`.

We also explored providing a default value:

`device_data.get("gateway", "Not specified")`

This returns the supplied default when the key is missing.

The important distinction:

- Use `[]` when the key is required.
- Use `.get()` when the key is optional.
- Use `.get(key, default)` when a sensible fallback is available.

This is an example of **defensive data access**: writing code that can handle incomplete or unpredictable data without unnecessarily crashing.

### 1.9 JSON Null and Python None

JSON uses `null` to represent the absence of a value.

Python represents the same concept using `None`.

For example:

```json
{
    "name": "Router",
    "gateway": null,
    "online": true
}
```

When Python deserializes this JSON, `null` becomes `None`.

We explored:

- How JSON `null` maps to Python `None`.
- How to check whether a value is `None` using `is None`.
- How Python converts `None` back into JSON `null` during serialization.

An important distinction:

A missing key and a key containing `null` are not necessarily the same thing.

A missing key does not exist in the object. A key containing `null` exists, but its value is explicitly empty.

### 1.10 Modifying JSON Data in Python

We explored how to update, add and delete values in data originally obtained from JSON.

The important principle is that we do not directly manipulate the JSON text as though it were a Python dictionary.

Instead, the process is:

1. Deserialize JSON into a Python object.
2. Modify that Python object.
3. Serialize the modified object back into JSON.

We explored three dictionary operations:

- **Update:** Change the value associated with an existing key.
- **Add:** Introduce a new key-value pair.
- **Delete:** Remove an existing key-value pair.

For example, changing a router's name or adding a gateway address happens to the Python dictionary after deserialization.

The resulting data can then be serialized into a new JSON string or written to a file.

**Mental model:** JSON is the representation used to store or exchange the data. Python objects are what we work with when manipulating that data in Python.

### 1.11 JSON Formatting and Readability

We explored two serialization options:

**`indent=4`**

Controls indentation when generating JSON.

An indentation of four spaces makes nested structures easier for humans to read. It is a formatting choice, not a requirement of JSON.

**`ensure_ascii=False`**

Allows non-ASCII characters to remain readable in the generated JSON rather than being represented using Unicode escape sequences.

These options affect how JSON is presented, not the fundamental meaning of the data.

### 1.12 Basic JSON Error Handling

We briefly explored what happens when Python encounters malformed JSON.

JSON must follow a specific syntax. Invalid formatting can prevent it from being decoded.

For example, malformed JSON may contain:

- Missing quotation marks.
- Incorrect separators.
- Unclosed objects or arrays.
- Invalid values.

Python raises a `JSONDecodeError` when JSON decoding fails because of invalid JSON syntax.

We used `try` and `except` to catch this error and prevent the program from terminating unexpectedly.

Error handling is only introduced briefly here. More comprehensive exception handling is left for a future lab.

---

## 2. Mental Models to Remember

These are the mental models that bring the concepts together.

### Model 1 — JSON as a Universal Data Language

Different applications may be written in different programming languages.

One application might use Python, another JavaScript, and another Java.

JSON provides a common format through which they can exchange structured information.

`Application A → JSON → Application B`

Neither application needs to use the same programming language. Both need to understand JSON.

### Model 2 — The JSON Conversion Cycle

Remember this cycle:

`Python → Serialize → JSON → Deserialize → Python`

- Serialization prepares Python data for JSON representation.
- Deserialization reconstructs Python data from JSON.

This is the foundation of almost everything we explored.

### Model 3 — The Four JSON Functions

Remember the difference between strings and files:

- `dumps()` — Python to JSON string.
- `loads()` — JSON string to Python.
- `dump()` — Python to JSON file.
- `load()` — JSON file to Python.

The additional `s` indicates string operations.

### Model 4 — JSON Is Not the Same as a Python Dictionary

A JSON object looks similar to a Python dictionary, but they are not identical.

JSON is a text-based data format. A Python dictionary is a native Python data structure.

For example:

- JSON uses `true`; Python uses `True`.
- JSON uses `null`; Python uses `None`.
- JSON uses arrays; Python uses lists.

They may represent similar information, but they belong to different systems.

### Model 5 — Data Modification Happens in Python

Think of JSON as the package in which data is delivered.

Once Python receives the package, it unpacks the data into native objects.

You work with those objects, modify them, and then package them back into JSON when necessary.

`JSON → Python dictionary → Modify → JSON`

### Model 6 — JSON as a Data Tree

A JSON object can contain other objects and arrays.

Imagine a network device:

- The device has a name.
- It has network settings.
- It has multiple interfaces.
- Each interface may have its own properties.

This creates a hierarchy of related information.

Understanding this tree structure makes navigating complex JSON data much easier.

---

## 3. Acronyms and Terminology

| Term | Full meaning | What it means |
|---|---|---|
| JSON | JavaScript Object Notation | A text-based format for representing structured data. |
| API | Application Programming Interface | A defined way for software systems to communicate. |
| CRUD | Create, Read, Update, Delete | Four common operations performed on data. |
| I/O | Input/Output | Reading data from or writing data to a source. |
| UTF | Unicode Transformation Format | A family of character encoding formats, including UTF-8. |
| ASCII | American Standard Code for Information Interchange | An older character encoding standard. |
| Serialization | — | Converting an object into a transferable or storable representation. |
| Deserialization | — | Reconstructing an object from its serialized representation. |
| Parsing | — | Analysing structured text to interpret its contents. |
| Schema | — | A definition of the expected structure and rules of data. |
| Nested data | — | Data structures contained within other data structures. |
| Key-value pair | — | A relationship between a key and its associated value. |

Note: CRUD is a general data-management concept. We explored related operations when modifying Python dictionaries, but did not build a complete CRUD application.

---

## 4. Practical Relevance to Engineering

JSON is widely used in real-world software and systems engineering.

Some common applications include:

**API communication**

Applications frequently receive JSON responses from APIs and send JSON requests to other services.

**Network configuration**

Routers, network tools and other infrastructure-related applications can use structured data to represent device configurations and settings.

**Application configuration**

Software can use JSON files to store settings, preferences and configuration values.

**Data storage and exchange**

JSON can be used to store structured information in files or transfer data between systems.

**AI engineering**

AI applications frequently work with structured inputs and outputs. JSON is especially useful when an application needs to exchange information with tools, services or other components in a predictable structure.

Understanding JSON is therefore an important foundation for working with APIs, automation, intelligent systems and agentic workflows.

---

## 5. What We Have Not Explored Yet

This lab covers the fundamentals. JSON has additional capabilities and related concepts that can be explored later.

These are deliberately recorded as future learning areas rather than being added to the scope of this lab.

### 5.1 Complex Python Data Types

We have not explored how to serialize Python data types that JSON does not directly support.

Examples include:

- Tuples.
- Sets.
- Dates and timestamps.
- Custom Python classes.
- Objects created from user-defined types.

An important detail: tuples are normally serialized as JSON arrays, but sets and custom class instances require additional handling.

### 5.2 Custom Serialization

Explore how to control the conversion of unsupported Python objects into JSON.

Topics include:

- The `default` parameter.
- Custom JSON encoder classes.
- The `JSONEncoder` class.
- Converting dates and custom objects into suitable JSON representations.

### 5.3 Custom Deserialization

Explore how to control how JSON data is reconstructed into Python objects.

Topics include:

- `object_hook`.
- `object_pairs_hook`.
- Custom decoding logic.
- Reconstructing complex objects from JSON.

### 5.4 Advanced Serialization Options

We only explored basic formatting options.

Other options worth investigating include:

- `sort_keys` — sorting object keys.
- `separators` — controlling separators and compactness.
- `skipkeys` — handling unsupported dictionary key types.
- `allow_nan` — controlling the handling of non-standard numeric values.

### 5.5 JSON Schema Validation

Explore how to define and validate the expected structure of JSON data.

For example, a network device record might be required to contain:

- A string name.
- A valid IP address.
- A Boolean online status.
- A list of interfaces.

Schema validation helps identify missing fields, incorrect data types and invalid structures before data is processed.

### 5.6 JSON Lines (NDJSON)

Explore an alternative format in which each line contains an independent JSON value.

This is useful when handling logs, event streams and large collections of records.

### 5.7 Large JSON Files and Streaming

Our experiments involved relatively small JSON structures.

Future exploration could cover:

- Processing large JSON files.
- Incremental parsing.
- Memory-efficient data processing.
- Streaming structured data.

### 5.8 Partial Data Updates

Explore how applications update selected portions of structured JSON data without unnecessarily replacing an entire document.

This could introduce concepts such as JSON Patch and JSON Merge Patch.

### 5.9 JSON in Real API Workflows

Apply the fundamentals to actual API communication.

Potential areas include:

- Making HTTP requests.
- Receiving JSON responses.
- Sending JSON request bodies.
- Reading response status codes.
- Handling API errors.
- Working with authentication and structured API data.

---

## 6. Lab Files

| File | Purpose |
|---|---|
| `json_data.py` | Contains the Python experiments exploring JSON concepts. |
| `device_info.json` | Sample JSON file generated during the file-writing experiment. |
| `README.md` | Documents the concepts explored, mental models and future learning areas. |

The JSON file is an example output generated by the script. The final dictionary modification experiment demonstrated updating Python data and serializing it again; it did not automatically replace the original JSON file.

---

## 7. Learning Outcomes

By completing this lab, I explored how to:

- Understand JSON structure and syntax.
- Identify JSON data types.
- Understand the relationship between JSON and Python data types.
- Serialize and deserialize data.
- Use Python's built-in `json` module.
- Distinguish between JSON strings and JSON files.
- Read and write JSON files.
- Work with nested JSON objects and arrays.
- Access dictionary values and handle missing keys.
- Understand JSON `null` and Python `None`.
- Add, update and delete dictionary values.
- Control JSON formatting.
- Recognize and handle basic JSON decoding errors.

**Overall takeaway:** JSON is more than a way to save data in a file. It is a standard format that allows different software systems to represent, exchange and interpret structured information. Understanding how Python converts between JSON and native data structures is a foundational skill for API development, automation, data engineering and AI engineering.

---

## Lab Status

**Completed — JSON Fundamentals**

Future topics are documented for reference and can be explored in subsequent labs without expanding the scope of this one.
