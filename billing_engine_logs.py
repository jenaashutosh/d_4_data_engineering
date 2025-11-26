
#Sequential timestamps (increments by 1 second)
#MSISDN per log line
#Random invoice IDs
#Random billing status: BILL_READY, BILL_GENERATED, BILL_SENT, BILL_FAILED, ADJUSTED
#Billing period (last 30 days)
#Usage summary: total calls (minutes), total SMS, total data (MB)
#Total charge, tax (GST 18%), net amount


import random
import datetime

# Random MSISDN generator
def random_msisdn():
    return "91" + "".join(str(random.randint(0, 9)) for _ in range(10))

# Random invoice status
def random_status():
    return random.choice(["BILL_READY", "BILL_GENERATED", "BILL_SENT", "BILL_FAILED", "ADJUSTED"])

# Random invoice ID
def random_invoice_id():
    return f"INV{random.randint(100000,999999)}"

# Random billing amount
def random_amount():
    return round(random.uniform(10.0, 5000.0), 2)

# Random billing period
def random_period(base_date):
    start = base_date - datetime.timedelta(days=30)
    end = base_date
    return start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d")

# Random usage summary
def random_usage_summary():
    return {
        "TOTAL_CALLS_MIN": random.randint(0, 500),
        "TOTAL_SMS": random.randint(0, 200),
        "TOTAL_DATA_MB": round(random.uniform(0, 5000), 2)
    }

# Generate logs
num_lines = 1000
base_time = datetime.datetime(2025, 1, 23, 12, 0, 0)
logs = []

for i in range(num_lines):
    ts = (base_time + datetime.timedelta(seconds=i)).strftime("%Y-%m-%d %H:%M:%S")
    msisdn = random_msisdn()
    invoice_id = random_invoice_id()
    status = random_status()
    period_start, period_end = random_period(base_time)
    usage = random_usage_summary()
    total_charge = random_amount()
    tax = round(total_charge * 0.18, 2)  # 18% GST
    net_amount = round(total_charge + tax, 2)

    log_line = (f"{ts} INFO BillingEngine - MSISDN={msisdn} INVOICE_ID={invoice_id} BILL_CYCLE={period_end[:7]} "
                f"PERIOD_START={period_start} PERIOD_END={period_end} TOTAL_CALLS_MIN={usage['TOTAL_CALLS_MIN']} "
                f"TOTAL_SMS={usage['TOTAL_SMS']} TOTAL_DATA_MB={usage['TOTAL_DATA_MB']} "
                f"TOTAL_CHARGE={total_charge} TAX={tax} NET_AMOUNT={net_amount} STATUS={status}")

    logs.append(log_line)

# Save to file
with open("billing_logs_1000lines.txt", "w") as f:
    f.write("\n".join(logs))

print("Generated 1,000 Billing Engine logs in 'billing_logs_1000lines.txt'.")
