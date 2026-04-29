from data_loader import load_reference_data
from validation import validate_input
from payload_generator import generate_payload
from api_handler import submit_request
from logger import log_message

def main():
    print("Vendor Booking Automation Started")

    data = load_reference_data()
    validated = validate_input(data)

    if validated:
        payload = generate_payload(data)
        response = submit_request(payload)

        log_message(f"API Response: {response}")

    print("Execution Completed")

if __name__ == "__main__":
    main()
