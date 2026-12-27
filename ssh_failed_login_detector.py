# SSH Failed Login Detector

# Open the log file
file = open("auth.log", "r")
logs = file.readlines()
file.close()

# Dictionary to store failed login counts
failed_attempts = {}

# Extract IP addresses and count failures
for log in logs:
    if "Failed password" in log:
        ip_address = log.split("from ")[1].split(" ")[0]

        if ip_address in failed_attempts:
            failed_attempts[ip_address] += 1
        else:
            failed_attempts[ip_address] = 1

# Detection threshold
threshold = 5

# Calculate report statistics
total_failed_attempts = sum(failed_attempts.values())
unique_ips = len(failed_attempts)

suspicious_ips = 0

for count in failed_attempts.values():
    if count >= threshold:
        suspicious_ips += 1

# Create report content
report = []

report.append("====================================")
report.append("        SSH SECURITY REPORT")
report.append("====================================")
report.append(f"Total Failed Login Attempts: {total_failed_attempts}")
report.append(f"Unique IP Addresses: {unique_ips}")
report.append(f"Suspicious IP Addresses: {suspicious_ips}")
report.append("------------------------------------")

for ip, count in failed_attempts.items():

    if count >= threshold:
        report.append(f"[ALERT] Suspicious IP: {ip}")
        report.append(f"Failed Attempts: {count}")
        report.append("Status: Possible Brute Force Activity")
    else:
        report.append(f"[INFO] IP: {ip}")
        report.append(f"Failed Attempts: {count}")
        report.append("Status: Below Threshold")

    report.append("------------------------------------")

# Display report in console
for line in report:
    print(line)

# Save report to file
output_file = open("security_report.txt", "w")

for line in report:
    output_file.write(line + "\n")

output_file.close()

print("\nSecurity report saved successfully!")