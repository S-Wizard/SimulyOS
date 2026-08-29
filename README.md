# OS Process Misbehavior Simulation and Detection System

A real-time web-based system for **simulating, monitoring, detecting, and terminating abnormal OS process behavior** in a controlled environment.

The project provides an interactive dashboard where users can create different types of process misbehaviors, configure their parameters, and observe how the system detects and responds to them through live metrics, alerts, logs, and an attack execution timeline.

## Features

### Process Misbehavior Simulation

The system currently supports three major types of misbehavior:

* **CPU Attack**

  * Configurable CPU intensity
  * Configurable duration
  * Configurable number of threads

* **Memory Attack**

  * Configurable memory allocation per step
  * Configurable allocation interval
  * Configurable duration

* **Unauthorized Access Attack**

  * Configurable access attempt rate
  * Configurable total attempts
  * Configurable retry delay
  * Multiple violation types:

    * File Access
    * Network Access
    * Privilege Escalation

### Real-Time Monitoring

The dashboard continuously monitors system behavior and displays:

* CPU utilization
* Memory utilization
* Detection alerts
* System logs
* Process activity

### Attack Execution Timeline

When an attack is started, an interactive timeline popup allows the user to observe the attack lifecycle.

The timeline is designed to show events such as:

```text
Attack Requested
       ↓
Process Created
       ↓
Misbehavior Generated
       ↓
Misbehavior Detected
       ↓
Corrective Action
       ↓
Process Terminated
       ↓
System Stabilized
```

Only events associated with the current attack are displayed in the timeline, while the main Logs panel continues to show system-wide events.

### Process Control

The system maintains the process IDs of simulated attacks and provides a **Stop All Attacks** function to terminate active attack processes.

### Modern Web Interface

The frontend provides:

* Dark-themed monitoring dashboard
* Responsive attack forms
* Loading states
* Real-time charts
* Alerts and logs
* Interactive attack timeline
* Clear feedback after user actions

---

# System Architecture

The project follows a layered architecture:

```text
                    ┌─────────────────────────────┐
                    │        User Interface       │
                    │      React + Tailwind CSS   │
                    └──────────────┬──────────────┘
                                   │
                              REST API
                                   │
                    ┌──────────────▼──────────────┐
                    │    Application Control      │
                    │        Flask Backend        │
                    └──────────────┬──────────────┘
                                   │
                    ┌──────────────▼──────────────┐
                    │   Algorithm & Data Layer    │
                    │ Monitoring + Detection      │
                    │ Shared State + Attack Logic │
                    └──────────────┬──────────────┘
                                   │
                    ┌──────────────▼──────────────┐
                    │     Simulator Processes     │
                    │ CPU / Memory / Access       │
                    └─────────────────────────────┘
                                   │
                    ┌──────────────▼──────────────┐
                    │      Visualization Layer    │
                    │ Charts / Alerts / Logs /    │
                    │ Attack Execution Timeline   │
                    └─────────────────────────────┘
```

---

# Project Structure

```text
os-process-misbehavior-simulator/
│
├── backend/
│   ├── app.py
│   │
│   ├── simulator/
│   │   ├── attack_dispatcher.py
│   │   ├── cpu_child.py
│   │   ├── memory_child.py
│   │   ├── unauthorized_child.py
│   │   └── protected_file.txt
│   │
│   └── web/
│       ├── attack_manager.py
│       └── shared_state.py
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   │
│   │   └── components/
│   │       ├── Layout.jsx
│   │       ├── Header.jsx
│   │       ├── CpuAttackForm.jsx
│   │       ├── MemoryAttackForm.jsx
│   │       ├── AccessAttackForm.jsx
│   │       ├── MetricsCharts.jsx
│   │       ├── AlertsPanel.jsx
│   │       ├── LogsPanel.jsx
│   │       └── AttackTimelineModal.jsx
│   │
│   ├── package.json
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   └── ...
│
└── README.md
```

> Adjust the folder structure above if your local project places `app.py` or the simulator files directly under the project root.

---

# Technologies Used

## Backend

* **Python**
* **Flask**
* **Flask-CORS**
* **psutil**

The Flask backend provides REST APIs for communication between the frontend and simulation engine.

## Frontend

* **React**
* **Vite**
* **Tailwind CSS**
* **JavaScript / JSX**

## Monitoring and Visualization

* Real-time system metrics
* Interactive charts
* Event logs
* Detection alerts
* Attack execution timeline

---

# Requirements

Make sure the following are installed:

* Python 3.x
* Node.js
* npm

Check your installations:

```bash
python --version
node --version
npm --version
```

---

# Backend Setup

Navigate to the backend/project directory:

```bash
cd os-process-misbehavior-simulator
```

Install the required Python packages:

```bash
pip install flask flask-cors psutil
```

If your project already contains a `requirements.txt`, use:

```bash
pip install -r requirements.txt
```

---

# Frontend Setup

Open a separate terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

The project uses Tailwind CSS 3.x. If setting up from scratch:

```bash
npm install -D tailwindcss@3.4.17 postcss autoprefixer
```

---

# Running the Project

The application uses **two terminals**.

## Terminal 1: Start the Backend

From the project directory:

```bash
python app.py
```

The Flask server will run on:

```text
http://localhost:5000
```

If your backend entry file is named `main.py`, use:

```bash
python main.py
```

## Terminal 2: Start the Frontend

Navigate to the frontend:

```bash
cd frontend
```

Run:

```bash
npm run dev
```

Vite will provide a local URL, normally:

```text
http://localhost:5173/
```

Open that URL in your browser.

---

# API Endpoints

## System Metrics

```http
GET /api/metrics
```

Returns current CPU and memory metrics.

---

## Alerts

```http
GET /api/alerts
```

Returns detected misbehavior alerts.

---

## Logs

```http
GET /api/logs
```

Returns system activity and detection logs.

---

## Create Attack

```http
POST /api/attack/create
```

Creates a selected misbehavior based on the supplied attack type and parameters.

### CPU Example

```json
{
  "type": "cpu",
  "params": {
    "intensity": 90,
    "duration": 10,
    "threads": 1
  }
}
```

### Memory Example

```json
{
  "type": "memory",
  "params": {
    "chunk": 50,
    "interval": 1,
    "duration": 10
  }
}
```

### Unauthorized Access Example

```json
{
  "type": "access",
  "params": {
    "rate": 2,
    "total": 10,
    "delay": 0.1,
    "violation": "FILE_ACCESS"
  }
}
```

---

## Stop All Attacks

```http
POST /api/attack/stop
```

Terminates currently active simulated attack processes.

---

# How the System Works

The basic workflow is:

```text
User
 │
 ▼
Select Misbehavior
 │
 ▼
Configure Parameters
 │
 ▼
React Frontend
 │
 ▼
Flask REST API
 │
 ▼
Attack Dispatcher
 │
 ▼
Create Child Process
 │
 ▼
OS Resource / Access Activity
 │
 ▼
Monitoring & Detection
 │
 ├──────────────► Live Metrics
 │
 ├──────────────► Alerts
 │
 └──────────────► Logs
 │
 ▼
Corrective Action
 │
 ▼
Process Termination
 │
 ▼
System Stabilization
```

---

# Detection and Response

The system continuously observes the behavior of simulated processes.

When abnormal behavior is identified:

1. The monitoring component observes the abnormal activity.
2. The detection mechanism evaluates the activity against configured conditions.
3. An alert is generated.
4. The event is recorded in the system logs.
5. The offending process can be terminated.
6. The system records the stabilization event.
7. The frontend displays the complete sequence to the user.

This provides a practical demonstration of the relationship between **process creation, resource consumption, detection, and process management**.

---

# Attack Execution Timeline

The timeline is designed specifically to help users understand what happens internally after launching an attack.

For example:

```text
[INFO] User requested CPU attack
        ↓
[INFO] CPU process created
        ↓
[DETECT] Abnormal CPU activity detected
        ↓
[ACTION] Process terminated
        ↓
[STATUS] System stabilized
```

The main Logs panel displays broader system activity, while the timeline focuses on the lifecycle of the currently initiated attack.

---

# Protected File

The unauthorized access simulation can use a protected file such as:

```text
simulator/protected_file.txt
```

The file can contain dummy sensitive content for demonstration:

```text
TOP SECRET SYSTEM FILE
UNAUTHORIZED ACCESS PROHIBITED
```

The simulator attempts to access the protected resource and records the resulting access violation when the operating system denies the request.

**Only use this project on files, processes, and systems that you own or are authorized to test.**

---

# Educational Purpose

This project is primarily intended for **educational and experimental purposes**.

It demonstrates practical concepts related to:

* Operating system process management
* CPU scheduling and resource utilization
* Memory management
* Process monitoring
* Access control
* Anomaly and threshold-based detection
* Process termination
* Real-time system monitoring
* REST API communication
* Frontend-backend integration

Rather than simply displaying system statistics, the project allows users to **create controlled abnormal behavior and observe the resulting system response**.

---

# Future Enhancements

Possible future improvements include:

* User-created custom misbehavior profiles
* More process behavior types
* Advanced anomaly detection
* Machine-learning-based detection
* Process-level resource graphs
* Configurable detection thresholds
* Attack history and session management
* Exportable monitoring reports
* Detailed process information
* Multiple simultaneous attack tracking
* Improved event correlation
* Role-based access control
* Database-backed event storage

---

# Limitations

* The current system is intended for controlled experimentation rather than production security monitoring.
* Detection depends on the implemented monitoring and threshold logic.
* The system currently uses in-memory state for some monitoring information.
* Attack behavior is simulated and does not represent every possible form of real-world process misbehavior.
* Running resource-intensive simulations may temporarily affect the performance of the machine hosting the project.

---

# Project Objective

The primary goal of the project is to provide an **interactive and controlled environment for understanding OS process misbehavior, its detection, and its mitigation**.

The combination of configurable process simulations, real-time monitoring, automated response, and visual event tracking makes the system useful as a practical demonstration of operating system process management and monitoring concepts.

---

## License

This project is intended for **academic and educational use**.
