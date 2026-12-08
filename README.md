# London Underground Journey Planner

**Group project:** University of Greenwich, COMP1828 Algorithms and Data Structures, in a team of 7

A set of Python tools that models the London Underground as a graph. Using real station and journey-time data, it can:

- check if a station is open
- find the quickest route between two stations
- find the route with the fewest stops
- Determine which portions of the lines might be closed without station isolation occurring

For each tool, we also timed the algorithm on networks of different sizes and compared the results with the theory.

## What each part does

| Task | Problem | Method |
|------|---------|--------|
| 1 | Is station X operational? | Chained hash table |
| 2 | Quickest journey by time | Dijkstra's algorithm (adjacency list graph) |
| 3 | Journey with the fewest stops | Breadth-first search (BFS) |
| 4 | Core backbone of the network | Minimum spanning tree (Kruskal's algorithm) |

## Key results

- Hash table lookups stayed almost flat as the data grew, which matches the expected O(1) average time.
- Dijkstra and BFS run times grew with network size (100 to 1000 stations), as the theory predicts.
- Using the real data, the minimum spanning tree linked all **270 stations** and found **42 connections** that could be closed for engineering work without cutting any station off.
- When only the backbone was used, a test journey took **12 minutes longer**. This shows that the extra connections save passengers real time.

![Hash table lookup time vs n](membership_vs_n.png)

![MST performance analysis](mst_performance_analysis.png)

## My part

I worked on:

- **Task 1a and 1b (hash table):** chose the chained hash table, worked through it by hand, coded it, timed lookups as the data grew, and tested it on the real station list. My tests covered a real station, a misspelled one and a made-up one.
- **Task 2a (Dijkstra):** traced the shortest path by hand on a small network and checked the code gave the same answer.
- **Task 3b (BFS timing):** generated random networks, timed BFS on 100 random journeys per size, and plotted the results.
- **Task 4a (minimum spanning tree):** chose the MST approach, traced Kruskal's algorithm by hand, and wrote the code that finds which connections can be closed.

## Built with

- Python
- pandas (to read the Excel data), NetworkX, matplotlib
- clrsPython, the code library that goes with the textbook *Introduction to Algorithms* (provided by the module)

## How to run

1. Install the libraries:
   ```
   pip install pandas openpyxl networkx matplotlib numpy
   ```
2. Download clrsPython and put it in the project folder.
3. Run a task, for example:
   ```
   python task2a_shortest_path.py
   ```

## Credits

- Built with my 6 teammates on COMP1828 at the University of Greenwich.
- clrsPython: Cormen, T. H., Leiserson, C. E., Rivest, R. L. and Stein, C. (2022) *Introduction to Algorithms*, 4th edn. MIT Press.
