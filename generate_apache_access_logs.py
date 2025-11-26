import random
import datetime


# Function to generate random IP addresses
def random_ip():
    return ".".join(str(random.randint(1, 255)) for _ in range(4))


# Function to generate random HTTP methods
def random_method():
    return random.choice(["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"])


# Function to generate random URLs
def random_path():
    paths = ["/", "/index.html", "/login", "/dashboard", "/api/data", "/images/logo.png", "/css/style.css"]
    return random.choice(paths)


# Function to generate random HTTP status codes
def random_status():
    return random.choice([200, 201, 301, 302, 400, 401, 403, 404, 500, 502, 503])


# Function to generate random user agents
def random_user_agent():
    agents = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
        "curl/7.64.1",
        "PostmanRuntime/7.26.8",
        "Python-urllib/3.9"
    ]
    return random.choice(agents)


# Generate 1000 access log lines
num_lines = 1000
base_time = datetime.datetime(2025, 1, 23, 12, 0, 0)

logs = []
for i in range(num_lines):
    ip = random_ip()
    user = "-"  # anonymous user
    timestamp = (base_time + datetime.timedelta(seconds=i)).strftime("%d/%b/%Y:%H:%M:%S +0000")
    method = random_method()
    path = random_path()
    protocol = "HTTP/1.1"
    status = random_status()
    size = random.randint(100, 5000)
    referrer = "-"
    user_agent = random_user_agent()

    log_line = f'{ip} {user} [{timestamp}] "{method} {path} {protocol}" {status} {size} "{referrer}" "{user_agent}"'
    logs.append(log_line)

# Save to a file
with open("access_logs_1000lines.txt", "w") as f:
    f.write("\n".join(logs))

print("File 'access_logs_1000lines.txt' generated successfully.")
