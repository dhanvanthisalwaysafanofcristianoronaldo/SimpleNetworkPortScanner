# Simple Network Port Scanner

A beginner-friendly Python tool to scan a range of ports on a specified host, with timeout and basic service name detection.

## Features

- Scans a user-specified range of ports on a target IP or hostname.
- Uses a timeout for each connection to prevent long scans.
- Prints a list of open ports along with known service names (if available).
- Clear, modular, easy-to-understand code using Python's standard library only.

## Usage

1. Download or clone this repository.
2. Run the script:

    python port_scanner.py

3. Follow the prompts for the target, start port, and end port.
4. See the list of open ports.

## Requirements

- Python 3.x
- Uses only the standard `socket` library.

## Concepts Used

- Socket programming for port scanning.
- Timeout with `settimeout()` to prevent scanning delays.
- `getservbyport()` to attempt a simple port description.
- Input validation, function encapsulation, and code comments.

## Ethical Notice

**Only scan networks and systems you are authorized to scan. Unauthorized scanning is illegal and unethical. Never scan public IPs or other people's devices without explicit permission.**
