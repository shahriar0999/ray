import ray
import time

# 1. Initialize Ray (starts a local cluster)
ray.init()

# 2. Define a remote function
@ray.remote
def slow_task(x):
    time.sleep(1)  # Simulates work
    return x * x

# 3. Launch tasks asynchronously (non-blocking!)
futures = [slow_task.remote(i) for i in range(4)]

# 4. Get results (blocking, waits for all to finish)
results = ray.get(futures)
print(results)  # [0, 1, 4, 9]

# 5. Shutdown
ray.shutdown()