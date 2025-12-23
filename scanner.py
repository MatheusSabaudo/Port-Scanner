#!/bin/python3

# Syntax: python3 scanner.py <ip>

import sys
import socket
from datetime import datetime

# Target

if len(sys.argv) == 2:
	target = socket.gethostbyname(sys.argv[1]) #Translate hostname to IPv4
else:
	print("Invalid amount of arguments.")
	print("Syntax: python3 scanner.py <ip>")
	
# Banner

print("-" * 50)
print("Scanning ip target: " + target)
print("Time started: " +str(datetime.now()))
print("-" * 50)


# Scanning

try:
	for port in range(1,1000): # Run the first 1000 ports
		conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
		socket.setdefaulttimeout(1) # Run a timer 1s for each port scan
		result = conn.connect_ex((target, port))
		if result == 0:
			print(f"Port {port} is open")
		conn.close()

except KeyboardInterrupt:
	print("\nExiting program.")
	sys.exit()
	
except socket.gaierror:
	print("\nHostname could not be resolved.")
	sys.exit()
	
except socket.error:
	print("\nCould not connect to server.")
	sys.exit()
	
