
# Option C is Online Charging System (OCS) / Charging logs — these simulate real-time debits, credits, quota updates, and balance changes for telecom subscribers. These are often used in prepaid/postpaid billing, promotions, and real-time charging systems.


#1,000 sequential timestamps
#Random MSISDNs
#Event types: DEBIT, CREDIT, QUOTA_UPDATE, BALANCE_CHECK
#Service type: VOICE, DATA, SMS, ROAMING_VOICE, ROAMING_DATA
#Amount debited/credited
#Balance before/after transaction
#Result: SUCCESS, FAILED, LOW_BALANCE, QUOTA_EXCEEDED


import random
import datetime


# Random MSISDN generator
def random_msisdn():
    return "91" + "".join(str(random.randint(0, 9)) for _ in range(10))


# Random event type
def random_event():
    return random.choice(["DEBIT", "CREDIT", "QUOTA_UPDATE", "BALANCE_CHECK"])


# Random service type
def random_service():
    return random.choice(["VOICE", "DATA", "SMS", "ROAMING_VOICE", "ROAMING_DATA"])


# Random result
def random_result():
    return random.choice(["SUCCESS", "FAILED", "LOW_BALANCE", "QUOTA_EXCEEDED"])


# Random balance
def random_balance():
    return round(random.uniform(0.0, 1000.0), 2)


# Base timestamp
base_time = datetime.datetime(2025, 1, 23, 12, 0, 0)

logs = []

for i in range(1000):
    ts = (base_time + datetime.timedelta(seconds=i)).strftime("%Y-%m-%d %H:%M:%S")
    msisdn = random_msisdn()
    event = random_event()
    service = random_service()
    amount = round(random.uniform(1.0, 500.0), 2) if event in ["DEBIT", "CREDIT"] else 0.0
    balance_before = random_balance()
    balance_after = balance_before - amount if event == "DEBIT" else balance_before + amount
    result = random_result()

    log_line = (f"{ts} INFO OnlineCharger - MSISDN={msisdn} EVENT={event} SERVICE={service} "
                f"AMOUNT={amount} BALANCE_BEFORE={balance_before} BALANCE_AFTER={balance_after} RESULT={result}")
    logs.append(log_line)

# Save to a file
with open("ocs_logs_1000lines.txt", "w") as f:
    f.write("\n".join(logs))

print("Generated 1,000 OCS logs in 'ocs_logs_1000lines.txt'.")