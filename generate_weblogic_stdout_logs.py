import datetime
import random


# Function to generate synthetic WebLogic logs
def generate_weblogic_logs(num_lines=1000):
    levels = ["Info", "Notice", "Warning", "Error"]
    subsystems = ["WebLogicServer", "JDBC", "Security", "Deployment", "Deployer", "Cluster", "JMS", "HTTP", "GC"]
    base_time = datetime.datetime(2025, 1, 23, 10, 0, 0)

    logs = []
    for i in range(num_lines):
        ts = (base_time + datetime.timedelta(seconds=i)).strftime("%b %d, %Y %I:%M:%S %p PST")
        level = random.choice(levels)
        subsystem = random.choice(subsystems)
        code = f"BEA-{random.randint(0, 999999):06d}"
        msg = f"Synthetic log entry number {i + 1} for {subsystem} subsystem."
        logs.append(f"<{ts}> <{level}> <{subsystem}> <{code}> <{msg}>")
    return "\n".join(logs)


# Generate 1000 logs
weblogic_logs = generate_weblogic_logs(1000)

# Save to file
with open("weblogic_stdout_1000lines.txt", "w") as f:
    f.write(weblogic_logs)

print("File 'weblogic_stdout_1000lines.txt' has been generated successfully.")
