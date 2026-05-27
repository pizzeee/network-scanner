This is a lightweight and fast python script to scan your local network for active devices and retrieve their hostnames. It uses native network tools to map your network in seconds.

## Features
* **Automated IP detection:** Automatically finds your computer's local IP address and determines the network range.
* **Device identification:** Attempts to perform a reverse DNS lookup to display the device name for each active IP.
* **Clean:** Hides system command outputs to keep your terminal clean and readable.

## How it works
The script forces a temporary socket connection to get your local IP, extracts the network base (`192.168.5.`), and then runs a loop pinging devices from `.1` to `.255`. If a device responds, it queries the local router for its name.

### Prerequisites
* Python 3.10 or higher.
* Windows OS.

### Running
1. Clone or download this repository to your computer.
2. Open your terminal inside the project folder.
3. Run the script using `uv`:
   
   uv run scanner.py