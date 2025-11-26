import random
import datetime

# Random IP generator
def random_ip():
    return ".".join(str(random.randint(1, 255)) for _ in range(4))

# Random user-agents
def random_user_agent():
    agents = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
        "curl/7.68.0",
        "PostmanRuntime/7.26.8",
        "Python-urllib/3.9"
    ]
    return random.choice(agents)

# Random URL paths
def random_path():
    paths = [
        "/",
        "/index.html",
        "/login",
        "/api/data",
        "/images/logo.png",
        "/about",
        "/dashboard",
        "/static/app.js"
    ]
    return random.choice(paths)

# Random HTTP method
def random_method():
    return random.choice(["GET", "POST", "PUT", "DELETE", "HEAD", "OPTIONS"])

# Random HTTP status
def random_status():
    return random.choice([200, 201, 301, 302, 400, 401, 403, 404, 500, 502, 503])


# Generate 1000 IIS logs
num_lines = 1000
base_time = datetime.datetime(2025, 1, 23, 12, 0, 0)

lines = []

# IIS W3C headers
header = [
    "#Software: Microsoft Internet Information Services 10.0",
    "#Version: 1.0",
    f"#Date: {base_time.strftime('%Y-%m-%d %H:%M:%S')}",
    "#Fields: date time s-ip cs-method cs-uri-stem cs-uri-query s-port cs-username c-ip cs(User-Agent) sc-status sc-substatus sc-win32-status time-taken"
]

lines.extend(header)

# Generate log entries
for i in range(num_lines):
    t = base_time + datetime.timedelta(seconds=i)
    date = t.strftime("%Y-%m-%d")
    time = t.strftime("%H:%M:%S")

    s_ip = random_ip()                # server IP
    method = random_method()
    uri = random_path()
    query = "-"                      # keep simple, can randomize
    port = random.choice([80, 443])
    user = "-"                       # anonymous
    client_ip = random_ip()
    agent = random_user_agent()
    status = random_status()
    substatus = random.choice([0, 1, 2, 3])
    win32 = random.choice([0, 64, 123, 995])
    taken = random.randint(5, 500)   # ms

    log_line = f"{date} {time} {s_ip} {method} {uri} {query} {port} {user} {client_ip} \"{agent}\" {status} {substatus} {win32} {taken}"
    lines.append(log_line)

# Save output
with open("iis_logs_1000lines.log", "w") as f:
    f.write("\n".join(lines))

print("Generated: iis_logs_1000lines.log")
