#CDR logs (VOICE, DATA, SMS, ROAMING)
#Billing logs (invoice, total charge, tax, net amount, status)
#OCS logs (debit/credit, balance updates, quota checks)
#Fraud logs (SIM box, high usage anomalies, roaming mismatches)
#Sequential timestamps
#Random MSISDNs, charges, usage, risk scores
#Realistic format for analytics, Logstash ingestion, or testing BI pipelines


import random
import datetime

# Helpers
def random_msisdn():
    return "91" + "".join(str(random.randint(0,9)) for _ in range(10))

def random_call_type():
    return random.choice(["VOICE", "SMS", "DATA", "ROAMING_VOICE", "ROAMING_DATA"])

def random_cell():
    regions = ["MUM", "DEL", "BLR", "CHN", "HYD"]
    techs = ["LTE", "3G", "5G"]
    return f"{random.choice(regions)}-{random.choice(techs)}-{random.randint(1000,9999)}"

def random_rateplan():
    return random.choice(["STANDARD", "PREMIUM_LOCAL", "5G_ULTRA", "LIMITED_1GB", "INTL_SINGAPORE"])

def random_charge():
    return round(random.uniform(0.1, 150.0), 2)

def random_duration():
    return random.randint(1, 3600)

def random_usage():
    return round(random.uniform(0.1, 500.0), 2)

def random_status():
    return random.choice(["SUCCESS", "FAILED", "BLOCKED"])

def random_invoice_id():
    return f"INV{random.randint(100000,999999)}"

def random_billing_status():
    return random.choice(["BILL_READY", "BILL_GENERATED", "BILL_SENT", "BILL_FAILED", "ADJUSTED"])

def random_event_type():
    return random.choice(["DEBIT", "CREDIT", "QUOTA_UPDATE", "BALANCE_CHECK"])

def random_service_type():
    return random.choice(["VOICE", "DATA", "SMS", "ROAMING_VOICE", "ROAMING_DATA"])

def random_fraud_event():
    return random.choice(["SUSPECTED_SIM_BOX", "HIGH_USAGE_ANOMALY", "ROAMING_MISMATCH", "MULTIPLE_RECHARGE_ALERT"])

# Generate logs
num_lines = 1000
base_time = datetime.datetime(2025, 1, 23, 10, 0, 0)
logs = []

for i in range(num_lines):
    ts = (base_time + datetime.timedelta(seconds=i)).strftime("%Y-%m-%d %H:%M:%S")
    msisdn = random_msisdn()
    log_type = random.choices(
        ["CDR", "BILLING", "OCS", "FRAUD"], weights=[0.4, 0.25, 0.25, 0.1]
    )[0]

    if log_type == "CDR":
        call_type = random_call_type()
        cell = random_cell()
        rateplan = random_rateplan()
        if call_type in ["VOICE", "ROAMING_VOICE"]:
            duration = random_duration()
            dest = random_msisdn()
            charge = random_charge()
            log_line = f"{ts} INFO CDRProcessor - MSISDN={msisdn} CALL_TYPE={call_type} ORIGIN={msisdn} DEST={dest} DURATION={duration} CELL_ID={cell} RATEPLAN={rateplan} CHARGE={charge} STATUS={random_status()}"
        elif call_type in ["DATA", "ROAMING_DATA"]:
            usage = random_usage()
            charge = random_charge()
            log_line = f"{ts} INFO CDRProcessor - MSISDN={msisdn} CALL_TYPE={call_type} USAGE_MB={usage} CELL_ID={cell} RATEPLAN={rateplan} CHARGE={charge} STATUS={random_status()}"
        else:  # SMS
            count = random.randint(1,5)
            dest = random_msisdn()
            charge = random_charge()
            log_line = f"{ts} INFO CDRProcessor - MSISDN={msisdn} CALL_TYPE=SMS ORIGIN={msisdn} DEST={dest} COUNT={count} CELL_ID={cell} RATEPLAN={rateplan} CHARGE={charge} STATUS={random_status()}"

    elif log_type == "BILLING":
        invoice_id = random_invoice_id()
        period_start = (base_time - datetime.timedelta(days=30)).strftime("%Y-%m-%d")
        period_end = base_time.strftime("%Y-%m-%d")
        total_charge = random_charge() * 10
        tax = round(total_charge * 0.18, 2)
        net_amount = round(total_charge + tax, 2)
        log_line = (f"{ts} INFO BillingEngine - MSISDN={msisdn} INVOICE_ID={invoice_id} BILL_CYCLE={period_end[:7]} "
                    f"PERIOD_START={period_start} PERIOD_END={period_end} TOTAL_CHARGE={total_charge} TAX={tax} NET_AMOUNT={net_amount} "
                    f"STATUS={random_billing_status()}")

    elif log_type == "OCS":
        event = random_event_type()
        service = random_service_type()
        amount = random_charge() if event in ["DEBIT", "CREDIT"] else 0.0
        balance_before = random_charge() * 5
        balance_after = balance_before - amount if event == "DEBIT" else balance_before + amount
        log_line = (f"{ts} INFO OnlineCharger - MSISDN={msisdn} EVENT={event} SERVICE={service} "
                    f"AMOUNT={amount} BALANCE_BEFORE={balance_before} BALANCE_AFTER={balance_after} RESULT={random_status()}")

    else:  # FRAUD
        event = random_fraud_event()
        cell = random_cell()
        risk_score = random.randint(50, 100)
        log_line = f"{ts} WARN FraudEngine - MSISDN={msisdn} EVENT={event} CELL_ID={cell} RISK_SCORE={risk_score} ACTION=FLAGGED"

    logs.append(log_line)

# Save to file
with open("telecom_mixed_logs_1000lines.txt", "w") as f:
    f.write("\n".join(logs))

print("Generated 1,000 mixed telecom logs in 'telecom_mixed_logs_1000lines.txt'.")