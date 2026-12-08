#Empirical Performance Measurement
import time
import random
import matplotlib.pyplot as plt
from chained_hashtable import ChainedHashTable  # making sure filename matches exactly

# Building a Chained Hash Table for a dataset
def build_table(n):
    """Creates a ChainedHashTable and inserts n unique station names (0 to n-1)."""
    table = ChainedHashTable(7)  # bucket size fixed to 7 for simplicity
    dataset = [str(i) for i in range(n)]  # shows station names as '0', '1', ..., 'n-1'
    for station in dataset:
        table.insert(station)
    return table, dataset


# Measure average lookup time
def measure_avg_lookup_time(table, dataset, num_queries=1000):
    """Measures the average lookup time across random queries."""
    num_hits = min(len(dataset), num_queries // 2)  # this is to prevent sampling errors
    hits = random.sample(dataset, num_hits)
    misses = [f"Fake_{i}" for i in range(num_queries - num_hits)]
    queries = hits + misses
    random.shuffle(queries)

    start = time.perf_counter()
    for q in queries:
        table.search(q)
    end = time.perf_counter()

    avg_time = (end - start) / num_queries
    return avg_time


# Running experiments for different dataset sizes
def run_experiment():
    print("Starting empirical measurement...\n")

    dataset_sizes = [1000, 5000, 10000, 25000, 50000]
    avg_times = []

    for n in dataset_sizes:
        table, dataset = build_table(n)
        avg_time = measure_avg_lookup_time(table, dataset)
        avg_times.append(avg_time)
        print(f"Dataset size n={n:<6} → Average lookup time = {avg_time * 1e6:.3f} µs")

    # Plot the results
    plt.figure(figsize=(8, 5))
    plt.plot(dataset_sizes, [t * 1e6 for t in avg_times],
             marker="o", linestyle="-", linewidth=2, color='b')
    plt.title("Average Time per Status Check vs Dataset Size")
    plt.xlabel("Dataset Size (n)")
    plt.ylabel("Average Lookup Time (µs)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("membership_vs_n.png")  # save plot
    plt.show()

    print("\n✅ Results saved as 'membership_vs_n.png'")


#  Running  everything
if __name__ == "__main__":
    run_experiment()


