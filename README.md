# Port-Scanner

# Python Port Scanner

A simple **TCP port scanner written in Python** that scans the first 1000 ports of a target host using IPv4 sockets.

⚠️ **Educational use only**: Scan only systems you own or have explicit permission to test.

---

## 📁 Project Structure

```text
.
├── scanner.py   # TCP port scanner
└── README.md    # Project documentation
```

---

## 🧩 Code Overview

```python
#!/bin/python3

# Syntax: python3 scanner.py <ip>

import sys
import socket
from datetime import datetime
```

### Target Resolution

```python
if len(sys.argv) == 2:
    target = socket.gethostbyname(sys.argv[1])
else:
    print("Invalid amount of arguments.")
    print("Syntax: python3 scanner.py <ip>")
```

* Accepts an **IP address or hostname** as a command-line argument
* Resolves hostnames to IPv4 using `gethostbyname()`

---

## 🏷 Banner Output

```python
print("-" * 50)
print("Scanning ip target: " + target)
print("Time started: " + str(datetime.now()))
print("-" * 50)
```

Displays:

* Target IP
* Scan start time

---

## 🔍 Scanning Logic

```python
for port in range(1, 1000):
    conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(1)
    result = conn.connect_ex((target, port))
    if result == 0:
        print(f"Port {port} is open")
    conn.close()
```

### How it Works

* Scans **ports 1–999**
* Uses **TCP connect scan** (`connect_ex()`)
* Timeout set to **1 second per port**
* If `connect_ex()` returns `0`, the port is open

---

## ⚙️ Requirements

* Python **3.x**
* Network access to the target host

No external libraries required.

---

## ▶️ How to Run

```bash
python3 scanner.py <ip-or-hostname>
```

### Example

```bash
python3 scanner.py 192.168.1.1
python3 scanner.py example.com
```

---

## 🛑 Error Handling

The script safely handles:

* `KeyboardInterrupt` → Graceful exit with `CTRL + C`
* `socket.gaierror` → Hostname resolution failure
* `socket.error` → Connection errors

---

## 🚀 Possible Improvements

* Scan full port range (1–65535)
* Add multithreading for faster scans
* Identify services and banners
* Export results to a file
* Add verbosity levels

---

## 🔐 Legal Disclaimer

This tool is intended for **learning and authorized security testing only**.
Unauthorized scanning of networks or systems may be illegal.

---

## 📜 License

Released under the **MIT License**.

---

## 👤 Author

Created by **Matteo Sabaudo**

Feel free to fork, modify, and improve this project.
