import psutil
import platform
from datetime import datetime
def get_system_info():
    print("=====SYSTEM INFORMATION=====")
    print("Operating System:",platform.system())
    print("OS Version:",platform.release())
    print("Processor:",platform.processor())
def get_system_health():
    cpu=psutil.cpu_percent()
    memory=psutil.virtual_memory().percent
    disk=psutil.disk_usage("/").percent
    return cpu, memory, disk
def check_health(cpu, memory, disk):
    print("\n======HEALTH STATUS========")
    if cpu>80:
        print("CPU: WARNING-High usage")
    else:
        print("CPU: NORMAL")
    if memory>80:
        print("MEMORY: WARNING-High usage")
    else:
        print("MEMORY: NORMAL")
    if disk>80:
        print("DISK: WARNING-High usage")
    else:
        print("DISK: NORMAL")
def main():
    while True:
        print("\n======SYSTEM HEALTH MONITOR=======")
        print("1. System Information")
        print("2. Check System Health")
        print("3. Exit")
        choice=input("Enter your choice:")
        if choice=="1":
            get_system_info()
        elif choice=="2":
            cpu, memory, disk=get_system_health()
            print("\n======SYSTEM HEALTH=====")
            print(f"CPU Usage: {cpu}%")
            print(f"Memory Usage: {memory}%")
            print(f"Disk Usage:{disk}%")
            check_health(cpu, memory, disk)
        elif choice=="3":
            print("Exiting Health Monitor System.....")
            break
        else:
            print("Invalid choice. please select 1, 2, or 3.")
main()


