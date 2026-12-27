# SSH Failed Login Detector

## Project Overview
A Python-based cybersecurity project that analyzes SSH authentication logs to detect repeated failed login attempts and identify potentially suspicious IP addresses.

## Objective
To simulate a basic SOC Analyst log investigation by identifying possible brute-force login activity.

## Technologies Used
- Python
- PyCharm
- SSH Authentication Logs

## Features
- Reads SSH authentication logs.
- Extracts source IP addresses.
- Counts failed login attempts per IP.
- Detects suspicious IP addresses.
- Uses a configurable detection threshold.
- Generates a security report.
- Saves the report as security_report.txt.

## Detection Logic
An IP address is flagged as suspicious if it has 5 or more failed login attempts in the analyzed log file.

## Sample Detection
IP Address: 192.168.1.30
Failed Attempts: 8
Status: Possible Brute Force Activity

## Project Files
- ssh_failed_login_detector.py
- auth.log
- security_report.txt
- README.md

## Limitations
- Uses simulated SSH log data.
- Detection is based on a fixed threshold.
- Does not perform real-time monitoring.
- Does not automatically block IP addresses.

## Future Improvements
- Real-time log monitoring.
- CSV report generation.
- Timestamp-based detection.
- Integration with Splunk SIEM.