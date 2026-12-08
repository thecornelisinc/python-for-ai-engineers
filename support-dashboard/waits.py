# Wait times: how many hours five customers waited for a first reply.
import numpy as np

waits = np.array([3, 7, 2, 12, 5])
print(waits * 60)
print(f"Average wait: {waits.mean()} hours")
print(f"Longest wait: {waits.max()} hours")
print(waits > 4)
print(waits[waits > 4])
