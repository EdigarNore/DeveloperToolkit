import time
from tqdm import tqdm


# Simulate processing 100 records
records = range(1, 101)

print("Processing records...")

for record in tqdm(records, desc="Progress"):
    time.sleep(0.05)

print("Processing completed!")
