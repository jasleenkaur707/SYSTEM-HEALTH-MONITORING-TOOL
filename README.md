# System Health Monitoring Tool

## Project Overview

The **System Health Monitoring Tool** is a Python-based application that monitors the health of a computer system by collecting CPU, RAM, and Disk usage.

It uses the `psutil` library to collect real-time system resource information and displays the results through an interactive dashboard built with Streamlit.

The tool also checks resource usage against predefined warning thresholds and displays system health status. Additionally, it shows the top 5 running processes based on CPU usage.

## Features

- **CPU Monitoring:** Displays current CPU usage percentage.
- **RAM Monitoring:** Tracks memory utilization.
- **Disk Monitoring:** Displays disk space usage.
- **Warning Thresholds:** Uses an 80% threshold for CPU, RAM, and Disk.
- **System Health Status:** Displays whether resource usage is normal or high.
- **Top 5 Running Processes:** Shows the five processes with the highest CPU usage.
- **Timestamp:** Displays the last updated date and time.
- **Interactive Dashboard:** Presents system information using Streamlit.

## Technologies Used

- **Python** – Main programming language.
- **Streamlit** – Used to create the interactive dashboard.
- **Psutil** – Used to collect system resource and process information.
- **OS Module** – Used to identify the system drive.
- **Datetime** – Used to display the current timestamp.

## Project Structure

```text
System-Health-Monitoring-Tool/
│
├── main.py
├── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/jasleenkaur707/SYSTEM-HEALTH-MONITORING-TOOL.git
```

### 2. Navigate to the Project Folder

```bash
cd System-Health-Monitoring-Tool
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate
```

### 5. Install Required Libraries

```bash
pip install streamlit psutil
```

### 6. Run the Application

```bash
streamlit run main.py
```

The dashboard will open in your web browser.

## Warning Thresholds

The tool uses predefined warning thresholds to identify high resource utilization.

| Resource | Warning Threshold |
|---|---:|
| CPU Usage | 80% |
| RAM Usage | 80% |
| Disk Usage | 80% |

- **Below 80%:** Displays OK status.
- **80% or above:** Displays WARNING status.

## How It Works

1. The application collects CPU, RAM, and Disk usage using `psutil`.
2. It records the current date and time.
3. It compares resource usage against predefined warning thresholds.
4. It displays resource utilization using Streamlit metrics and progress bars.
5. It displays system health status for each resource.
6. It collects running process information and identifies the top 5 processes based on CPU usage.

## Python Concepts Used

- Functions
- Conditional Statements
- Loops
- Lists and Dictionaries
- Exception Handling
- Modules and Libraries
- Sorting using `sort()`
- List Slicing

## Challenges Faced

During development, I worked on understanding how to:

- Collect system resource information using `psutil`.
- Identify CPU, RAM, and Disk utilization.
- Implement warning thresholds for system resources.
- Handle process-related exceptions such as `NoSuchProcess` and `AccessDenied`.
- Retrieve and sort running processes based on CPU usage.
- Display system information using Streamlit components.
- Set up and run the application inside a Python virtual environment.

## Future Improvements

- Add automatic dashboard refresh.
- Generate system health reports.
- Add email notifications when resource usage becomes high.
- Improve process monitoring with additional resource details.

## Author

**Jasleen Kaur**

B.Tech – Computer Science and Engineering  
Specialization: Cyber Security and Internet of Things
