import random
import time

frames = 10
window = 3
max_window = 6
min_window = 1

print("Dynamic Sliding Window Protocol Simulation\n")

for i in range(1, frames + 1):
    print(f"Sending Frame {i}...")
    delay = random.uniform(0.2, 1.5)
    time.sleep(delay)

    # Simulate ACK or loss
    if random.random() < 0.2:
        print(f"❌ Frame {i} lost! Decreasing window size.")
        window = max(min_window, window - 1)
    else:
        print(f"✅ ACK received for Frame {i} in {delay:.2f}s")
        if delay < 0.8:
            window = min(max_window, window + 1)

    print(f"Current Window Size: {window}\n")
    time.sleep(0.5)

print("✅ All frames transmitted successfully.")
