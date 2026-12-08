# Using the chained_hashtable.py library

from chained_hashtable import ChainedHashTable

#  Hash function same as in the manual application
def manual_hash(key):
    """using same hash as used in manual Excel trace."""
    return sum(ord(c) for c in key)  # ASCII sum

#  Creating a Chained Hash Table with 7 buckets (m = 7)
print("=== Creating Chained Hash Table (m = 7) ===")
operational_stations = ChainedHashTable(7, hash_func=manual_hash)

# Adding the same 5 stations used in our manual part
stations = ["Aldgate", "BakerStreet", "CamdenTown", "Paddington", "Victoria"]
print("\n=== Inserting Stations ===")
for station in stations:
    operational_stations.insert(station)
    print(operational_stations)  # showing the internal state

# Showing the final table state
print("\n=== Final Hash Table State ===")
print(operational_stations)

# Membership checks
print("\n=== Membership Tests ===")
test_station = "Victoria"
if operational_stations.search(test_station):
    print(f"✓ '{test_station}' is OPERATIONAL")
else:
    print(f"✗ '{test_station}' is NOT FOUND")

test_station = "OxfordCircus"
if operational_stations.search(test_station):
    print(f"✓ '{test_station}' is OPERATIONAL")
else:
    print(f"✗ '{test_station}' is NOT FOUND")
