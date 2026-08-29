# System Health Monitor

A Python-based command-line system monitoring application that displays system information and monitors CPU, memory, and disk usage.

This project demonstrates how a Python application can be combined with basic DevOps practices such as Git, GitHub, Docker, and GitHub Actions.

---

## Features

- Display operating system information
- Display OS version
- Display processor information
- Monitor CPU usage
- Monitor memory usage
- Monitor disk usage
- Interactive command-line menu
- Dockerized application
- Automated CI using GitHub Actions
- Python syntax validation through CI

---

## Technologies Used

- Python 3
- psutil
- Docker
- Git
- GitHub
- GitHub Actions

---

## Project Structure

```text
System-Health-Monitor/
│
├── main.py
├── README.md
├── Dockerfile
├── .gitignore
│
└── .github/
    └── workflows/
        └── ci.yml

How the Application Works

The application provides an interactive command-line menu:

===== SYSTEM HEALTH MONITOR =====

1. System Information
2. Check System Health
3. Exit
Option 1 — System Information

Displays basic information about the system, including:

Operating system
OS version
Processor information

Option 2 — Check System Health

Checks current system resource usage, including:

CPU usage
Memory usage
Disk usage

The project uses the psutil library to retrieve system and resource information.

Option 3 — Exit

Closes the application.

Python Concepts Used

This project demonstrates several Python concepts:

Variables
Data types
Functions
Function calls
Conditional statements
if, elif, and else
while loops
User input
String formatting
Exception handling
Importing external libraries
Working with the psutil library
Running the Application Locally
1. Check Python Version

Make sure Python is installed:

python --version

or:

python3 --version
2. Install Dependencies

Install the psutil library:

pip install psutil
3. Run the Application
python main.py

The interactive menu will appear in the terminal.

Docker

This application is containerized using Docker.

Docker allows the application and its Python dependency to run in an isolated container environment.

Dockerfile

The Dockerfile:

Uses the official Python 3.12 slim image
Creates /app as the working directory
Copies the Python application into the container
Installs psutil
Starts the Python application
Build the Docker Image

From the project directory, run:

docker build -t system-health-monitor .

This creates a Docker image named:

system-health-monitor
Verify the Docker Image

Run:

docker images

You should see:

system-health-monitor
Run the Docker Container

Because the application requires interactive user input, run:

docker run -it --rm system-health-monitor

The application menu will appear:

===== SYSTEM HEALTH MONITOR =====

1. System Information
2. Check System Health
3. Exit

Select the required option.

To exit the application, select:

3
Docker Notes

The application uses psutil to access system information.

When running inside a Docker container, the environment is Linux-based, so disk monitoring uses:

/

instead of a Windows path such as:

C:\

This allows the application to run correctly inside the Linux-based Python Docker image.

Git and GitHub

Git is used for version control, while GitHub is used to store and manage the project repository remotely.

Common Git Commands

Check repository status:

git status

Stage changes:

git add .

Create a commit:

git commit -m "Update project"

Push changes to GitHub:

git push
GitHub Actions

This project uses GitHub Actions for Continuous Integration (CI).

The workflow is located at:

.github/workflows/ci.yml

The workflow automatically runs when code is pushed to the main branch or when a pull request is created.

CI Pipeline

The GitHub Actions workflow performs the following steps:

1. Checkout Repository

GitHub Actions checks out the latest version of the project.

2. Set Up Python

The workflow uses:

Python 3.12
3. Install Dependency

The workflow installs:

psutil
4. Check Python Syntax

The workflow runs:

python -m py_compile main.py

This checks whether the Python file contains valid Python syntax.

GitHub Actions Workflow

The workflow is defined in:

.github/workflows/ci.yml

The CI pipeline helps automatically validate the project whenever changes are pushed to GitHub.

DevOps Workflow

The project follows a basic DevOps workflow:

Python Application
       ↓
      Git
       ↓
    GitHub
       ↓
     Docker
       ↓
GitHub Actions CI
       ↓
Automated Validation

This demonstrates how application development can be combined with version control, containerization, and continuous integration.

What I Learned

Through this project, I learned how to build a Python-based system monitoring application using the psutil library.

I also practiced:

Managing source code using Git
Hosting projects on GitHub
Creating Docker images
Running Python applications inside Docker containers
Understanding Docker working directories
Handling differences between Windows and Linux environments
Creating GitHub Actions workflows
Automating Python syntax validation
Understanding the basics of Continuous Integration
Future Improvements

Possible future improvements include:

Add network usage monitoring
Add network speed monitoring
Add CPU temperature monitoring
Add battery monitoring
Add process monitoring
Add logging functionality
Generate system health reports
Store monitoring results
Add automated unit tests
Build a web-based monitoring dashboard
Deploy the monitoring application to the cloud
Add Prometheus and Grafana integration
Author

Salla Shreya

Project Status

Completed