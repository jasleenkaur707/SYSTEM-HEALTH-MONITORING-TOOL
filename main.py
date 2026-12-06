"""
Python System Health Monitoring Tool
Collects CPU, RAM, and Disk usage using psutil
and displays system health information on Streamlit.
"""
import time
import streamlit as st
import psutil
import os
from datetime import datetime


# Warning Thresholds
CPU_WARNING_THRESHOLD = 80
MEMORY_WARNING_THRESHOLD = 80
DISK_WARNING_THRESHOLD = 80


# Get CPU Usage
def get_cpu_usage():
    return psutil.cpu_percent(interval=1)


# Get RAM Usage
def get_memory_usage():
    return psutil.virtual_memory().percent


# Get Disk Usage
def get_disk_usage():
    system_drive = os.environ.get("SystemDrive", "C:") if os.name == "nt" else "/"
    return psutil.disk_usage(system_drive).percent


# Check System Health
def check_status(metric_name, usage, threshold):
    if usage >= threshold:
        return f"WARNING: {metric_name} usage is high!"
    return f"OK: {metric_name} usage is normal."


# Collect System Information
def collect_health_report():
    timestamp = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")

    cpu = get_cpu_usage()
    ram = get_memory_usage()
    disk = get_disk_usage()

    return timestamp, cpu, ram, disk


# Streamlit Dashboard
def main():

    st.set_page_config(
        page_title="System Health Monitor",
        page_icon="💻",
        layout="wide"
    )

    st.title("💻 System Health Monitoring Dashboard")
    st.subheader("System Resource Usage")

    st.write("Monitor your computer's system resources.")

    st.success("Dashboard is running successfully!")

    # Collect System Information
    timestamp, cpu, ram, disk = collect_health_report()

    st.caption(f"Last Updated: {timestamp}")

    # Display Resource Usage
    st.subheader("Resource Usage")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("CPU Usage", f"{cpu:.1f}%")
        st.progress(min(int(cpu), 100))
        st.caption(f"Warning Threshold: {CPU_WARNING_THRESHOLD}%")

    with col2:
        st.metric("RAM Usage", f"{ram:.1f}%")
        st.progress(min(int(ram), 100))
        st.caption(f"Warning Threshold: {MEMORY_WARNING_THRESHOLD}%")

    with col3:
        st.metric("Disk Usage", f"{disk:.1f}%")
        st.progress(min(int(disk), 100))
        st.caption(f"Warning Threshold: {DISK_WARNING_THRESHOLD}%")

    # System Health Status
    st.subheader("System Health Status")

    if cpu >= CPU_WARNING_THRESHOLD:
        st.error(check_status("CPU", cpu, CPU_WARNING_THRESHOLD))
    else:
        st.success(check_status("CPU", cpu, CPU_WARNING_THRESHOLD))

    if ram >= MEMORY_WARNING_THRESHOLD:
        st.error(check_status("RAM", ram, MEMORY_WARNING_THRESHOLD))
    else:
        st.success(check_status("RAM", ram, MEMORY_WARNING_THRESHOLD))

    if disk >= DISK_WARNING_THRESHOLD:
        st.error(check_status("Disk", disk, DISK_WARNING_THRESHOLD))
    else:
        st.success(check_status("Disk", disk, DISK_WARNING_THRESHOLD))



    # Top 5 Running Processes
    st.subheader("Top 5 Running Processes")

    processes = []

    for process in psutil.process_iter(["pid", "name", "memory_percent"]):
        try:
            process.cpu_percent(interval=None)
            processes.append(process)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    import time
    time.sleep(0.5)

    process_data = []

    for process in processes:
        try:
            process_data.append({
                "Process Name": process.name(),
                "PID": process.pid,
                "CPU Usage (%)": process.cpu_percent(interval=None),
                "RAM Usage (%)": round(process.memory_percent(), 2)
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    process_data.sort(
        key=lambda x: x["CPU Usage (%)"],
        reverse=True
    )

    top_processes = process_data[:5]

    if top_processes:
        st.dataframe(
            top_processes,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No process information available.")



if __name__ == "__main__":
    main()



