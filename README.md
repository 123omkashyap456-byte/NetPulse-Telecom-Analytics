# 📡 NetPulse – Telecom Analytics Dashboard

A telecom data analytics project built using **Apache Hadoop MapReduce, Java, Python, HTML, CSS and JavaScript** to analyse call records and monitor mobile tower performance.

## 🚀 Project Overview

NetPulse processes telecom call records and generates useful network performance statistics for different mobile towers.

The project uses Hadoop MapReduce to calculate:
- Total calls
- Successful calls
- Failed calls
- Dropped calls
- Average call duration

The processed results are displayed through an interactive web dashboard.

## ✨ Features

- Telecom call record processing using Hadoop MapReduce
- Mapper and Reducer implementation in Java
- Tower-wise data aggregation
- Interactive MapReduce workflow visualization
- Dashboard with call statistics
- Tower-wise performance analysis
- Integration with Hadoop output files

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Java | Mapper, Reducer and Driver |
| Apache Hadoop 3.5.0 | MapReduce processing |
| Python | Local web server |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Interactive dashboard |

## 🔄 MapReduce Workflow

1. **Input Data:** Reads telecom call records.
2. **Mapper:** Converts records into key-value pairs using tower ID as the key.
3. **Shuffle and Sort:** Groups records based on tower ID.
4. **Reducer:** Calculates call statistics for each tower.
5. **Final Output:** Displays processed results on the dashboard.

## 📊 Sample Results

| Tower | Total | Success | Failed | Dropped | Avg Duration |
|---|---:|---:|---:|---:|---:|
| TowerA | 3 | 2 | 1 | 0 | 100 |
| TowerB | 3 | 2 | 0 | 1 | 90 |
| TowerC | 2 | 1 | 1 | 0 | 125 |

**Overall Statistics:**
- Total Calls: 8
- Successful Calls: 5
- Failed Calls: 2
- Dropped Calls: 1

## 💻 Installation and Execution

### Requirements
- Windows 11
- Java JDK 17
- Apache Hadoop 3.5.0
- Python 3
- Git

### Run Hadoop MapReduce

Execute the Hadoop job using:

```cmd
hadoop jar C:\telecom-project\telecom-analysis.jar TelecomDriver file:///C:/telecom-data/input.txt file:///C:/telecom-data/telecom-output
```

### Run the Dashboard

1. Make sure the Hadoop output file exists.
2. Open the project folder.
3. Double-click `start-dashboard.bat`.
4. Open your browser at:

```text
http://localhost:8000
```

## 📁 Project Structure

```text
NetPulse/
│
├── README.md
├── server.py
├── start-dashboard.bat
│
└── telecom-analytics-website/
    └── index.html
```

## 🎯 Project Objective

The objective is to demonstrate how Hadoop MapReduce can process telecom call records and generate meaningful network performance statistics through an interactive dashboard.

## 👨‍💻 Project Information

**Project Name:** NetPulse – Telecom Analytics Dashboard

**Domain:** Big Data Technologies

**Processing Framework:** Apache Hadoop MapReduce

---

*Developed as an academic Big Data Technologies project.*