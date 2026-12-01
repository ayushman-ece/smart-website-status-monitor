# 🌐 Smart Website Status Monitor

## 📌 Project Overview
A Python command-line tool that checks website availability, measures response time, records HTTP status codes, and generates CSV reports.

## 🎯 Objectives
- Monitor website availability.
- Measure response times.
- Identify connection failures.
- Record website status information.
- Generate reports for analysis.

## ✨ Features
- Check multiple websites
- Online/offline detection
- HTTP status code tracking
- Response time measurement
- Timeout handling
- CSV report generation
- Command-line interface

## ⚙️ Workflow
1. Provide website URLs.
2. Send HTTP requests to each website.
3. Measure response time.
4. Record HTTP status codes.
5. Determine website availability.
6. Display results.
7. Export results to CSV.

## 🛠️ Technologies Used
- Python
- urllib
- time
- csv
- argparse
- datetime

## 📂 Project Structure

```text
smart-website-status-monitor/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation

```bash
git clone https://github.com/ayushman-ece/smart-website-status-monitor.git
cd smart-website-status-monitor
```

No external dependencies are required.

## ▶️ Usage

Check multiple websites:

```bash
python main.py google.com github.com youtube.com
```

Specify a report filename:

```bash
python main.py google.com github.com -o report.csv
```

## 🧠 Key Concepts Learned
- HTTP requests
- Website availability
- HTTP status codes
- Response time measurement
- Exception handling
- Command-line arguments
- CSV report generation
- Performance measurement

## ⚠️ Limitations
- Websites may block automated requests.
- Response time depends on internet connection.
- A reachable website may still return an HTTP error.
- Checks are performed sequentially.
- No continuous monitoring.

## 🔮 Future Improvements
- Continuous monitoring
- Email alerts
- Concurrent website checking
- Response-time graphs
- Historical monitoring data
- Web dashboard

## 👨‍💻 Author
**Ayushman Tiwari**

GitHub: [ayushman-ece](https://github.com/ayushman-ece)