import pandas as pd
import numpy as np
import time

print("Generating 10,000 fake books...")
df = pd.DataFrame({
    "book_id": range(1, 10001),
    "price": np.random.uniform(5.0, 50.0, 10000)
})

# METHOD 1: The Slow Loop
start_time = time.perf_counter()
fees_loop = []
for index, row in df.iterrows():
    fees_loop.append(row["price"] * 0.10)
print(f"🐢 Loop method took: {time.perf_counter() - start_time:.4f} seconds")

# METHOD 2: Vectorization (The Pro Way)
start_time = time.perf_counter()
fees_vector = df["price"] * 0.10
print(f"⚡ Vectorized method took: {time.perf_counter() - start_time:.4f} seconds")