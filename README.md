# Network Scanner

## 📌 Description

This project is a Python-based network scanning application with a graphical interface built using Qt Designer and PySide6
It scans a target IP address for open TCP ports and displays the results in a table.

---

## 🚀 Features

- TCP port scanning (ports 1 to 500)
- Detection of open ports
- Service identification when available
- Graphical user interface using Qt Designer and PySide6
- Real-time display of scan results
- Non-blocking scan using `QTimer`

---

## 📂 Project Structure

The project is composed of the following files:

- `main.py`  
  Contains the main application logic, including the `NetworkScanner` class, port scanning process, and GUI interaction.

- `network_scanner.ui`  
  Qt Designer file that defines the graphical interface layout (input field, button, and table widget).

- `ui_network_scanner.py`  
  Auto-generated Python file converted from `network_scanner.ui`. It contains the UI class used by `main.py`.

---

## ⚙️ How It Works

The application runs using `main.py`, which loads the interface from `ui_network_scanner.py`.

Inside `main.py`:

- The class `NetworkScanner` initializes the UI.
- The user enters a target IP address through the input field defined in `network_scanner.ui`.
- When the scan starts, ports from 1 to 500 are checked one by one.
- For each port:
  - A TCP connection attempt is made using Python `socket`.
  - If the connection succeeds, the port is considered open.
  - The service name is retrieved when possible.
- Results are displayed in the table widget defined in `network_scanner.ui`.

---

## 🧩 Key Files Interaction

- `network_scanner.ui` → defines the interface layout
- `ui_network_scanner.py` → converts UI into Python code
- `main.py` → runs the logic and connects UI with scanning system

---

## 📊 Output Behavior

- Open ports are displayed in a table
- Each row contains:
  - Port number
  - Service name (if detected)
  - Status (“OPEN”)

---

## ⚠️ Notes

- The scan range is fixed from port 1 to 500
- Some services may appear as unknown if not recognized
- The scan is performed sequentially using a timer for UI responsiveness

👨‍💻 Project Purpose

This project uses Qt Designer to build the graphical user interface, which is then converted into Python code and integrated with backend logic in main.py through ui_network_scanner.py.

---

## ▶️ Execution

Run the project using:

```bash
uv run main.py
🔧 Dependencies

Install required package:
```bash
uv add PySide6