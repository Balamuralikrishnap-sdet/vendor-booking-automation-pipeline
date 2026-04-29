import pandas as pd

def load_reference_data():
    print("Loading reference data...")
    return pd.DataFrame({
        "vendor_id": [1001],
        "booking_type": ["Standard"]
    })
