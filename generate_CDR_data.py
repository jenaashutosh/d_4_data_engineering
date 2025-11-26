### Timestamp MSISDN (subscriber number) Call type (VOICE / DATA / SMS / ROAMING) Origin / Destination (for calls/SMS) Duration (seconds for voice) Usage (MB for data) Cell ID Rate plan Charge amount Status


import random
import datetime

# Function to generate random MSISDN (Indian style)
def random_msisdn():
    return "91" + "".join(str(random.randint(0,9)) for _ in range(10))

# Random call type
def random_call_type():
    return random.choice(["VOICE", "SMS", "DATA", "ROAMING_VOICE", "ROAMING_DATA"])

# Random cell ID
def random_cell():
    regions = ["MUM", "DEL", "BLR", "CHN", "HYD"]
    techs = ["LTE", "3G", "5G"]
    return f"{random.choice(regions)}-{random.choice(techs)}-{random.randint(1000,9999)}"

# Random rate plan
def random_rateplan():
    return random.choice(["STANDARD", "PREMIUM_LOCAL", "5G_ULTRA", "LIMITED_1GB", "INTL_SINGAPORE"])

# Random charge
def random_charge():
    return round(random.uniform(0.1, 150.0), 2)

# Random duration in seconds
def random_duration():
    return random.randint(1, 3600)

# Random data usage in MB
def random_usage():
    return round(random.uniform(0.1, 500.0), 2)

# Random status
def random_status():
    return random.choice(["SUCCESS", "FAILED", "BLOCKED"])

# Base timestamp
base_time = datetime.datetime(2025, 1, 23, 10, 0, 0)

logs = []

for i in range(1000):
    ts = (base_time + datetime.timedelta(seconds=i)).strftime("%Y-%m-%d %H:%M:%S")
    msisdn = random_msisdn()
    call_type = random_call_type()
    cell = random_cell()
    rateplan = random_rateplan()
    status = random_status()

    if call_type in ["VOICE", "ROAMING_VOICE"]:
        duration = random_duration()
        charge = random_charge()
        dest = random_msisdn()
        log_line = f"{ts} INFO CDRProcessor - MSISDN={msisdn} CALL_TYPE={call_type} ORIGIN={msisdn} DEST={dest} DURATION={duration} CELL_ID={cell} RATEPLAN={rateplan} CHARGE={charge} STATUS={status}"
    elif call_type in ["DATA", "ROAMING_DATA"]:
        usage = random_usage()
        charge = random_charge()
        log_line = f"{ts} INFO CDRProcessor - MSISDN={msisdn} CALL_TYPE={call_type} USAGE_MB={usage} CELL_ID={cell} RATEPLAN={rateplan} CHARGE={charge} STATUS={status}"
    else:  # SMS
        count = random.randint(1,5)
        dest = random_msisdn()
        charge = random_charge()
        log_line = f"{ts} INFO CDRProcessor - MSISDN={msisdn} CALL_TYPE=SMS ORIGIN={msisdn} DEST={dest} COUNT={count} CELL_ID={cell} RATEPLAN={rateplan} CHARGE={charge} STATUS={status}"

    logs.append(log_line)

# Save to a file
with open("cdr_logs_1000lines.txt", "w") as f:
    f.write("\n".join(logs))

print("Generated 1,000 CDR logs in 'cdr_logs_1000lines.txt'.")
