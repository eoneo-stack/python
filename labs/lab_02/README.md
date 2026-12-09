
# Python Lab 02 — Network Connectivity Monitor

## Purpose

Explore how Python can interact with network services and use networking utilities to investigate internet connectivity and connection performance.

This lab focuses on experimenting with Python's networking capabilities and processing real network measurements.

## Concepts Explored

- **Socket Programming:** Using Python's `socket` module to establish network connections and test reachability.
- **Subprocess Management:** Executing Windows networking commands from Python using `subprocess`.
- **Output Processing:** Extracting useful information from command-line output using string manipulation.
- **Latency Measurement:** Collecting ping response times and calculating minimum, maximum and average latency.
- **Packet Loss:** Comparing transmitted and received packets to determine the percentage of packet loss.

## Implementation

The script:

1. Tests connectivity to an external server.
2. Executes four ping requests.
3. Extracts successful response times.
4. Calculates latency statistics.
5. Calculates packet loss from the ping statistics.

## Test Results

The script was tested against Cloudflare's public DNS server (`1.1.1.1`).

Example observed results:

- Connectivity: Available
- Packets sent: 4
- Packets received: 4
- Packets lost: 0
- Packet loss: 0.00%
- Average latency: 29.00 ms

*Results reflect one test session and may vary with network conditions.*

## Limitations

- Uses Windows-specific ping command syntax.
- Currently uses four ping requests per test.
- Latency measurements depend on the target server and network conditions.
- Packet statistics extraction depends on the Windows ping output format.

## Key Learning

This lab demonstrated how Python can combine its built-in networking capabilities with operating-system utilities to collect and interpret real network performance information.
