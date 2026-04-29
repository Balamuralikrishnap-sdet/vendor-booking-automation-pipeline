import json

def generate_payload(data):
    payload = {
        "vendor_id": int(data.iloc[0]["vendor_id"]),
        "booking_type": data.iloc[0]["booking_type"]
    }

    with open("../payloads/sample_payload.json", "w") as file:
        json.dump(payload, file, indent=4)

    return payload
