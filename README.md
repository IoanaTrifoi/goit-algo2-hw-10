# Algorithm Homework 10: Complexity and Greedy Strategies

This repository contains the implementation and analysis of two distinct algorithmic problems: performance comparison of **QuickSort** variations and an optimization problem for **Teacher Scheduling** using a greedy approach.

## Project Contents

* **`quicksort_comparison.py`**: A script that compares the execution time of Randomized vs. Deterministic QuickSort across different array sizes.
* **`schedule_greedy.py`**: A greedy algorithm implementation to assign teachers to subjects with minimal resource usage.

---

## Task 1: QuickSort Performance Analysis

The objective was to implement two versions of the QuickSort algorithm and measure their efficiency on random datasets.

### Implementation Details:
* **Randomized QuickSort**: Selects a pivot element randomly to avoid worst-case scenarios on sorted data.
* **Deterministic QuickSort**: Selects a fixed pivot (the middle element) for consistency.
* **Testing**: Both algorithms were tested on array sizes of 10k, 50k, 100k, and 500k elements.
* **Visualization**: The results are plotted using `matplotlib` to show the average execution time over 5 iterations per size.

---

## Task 2: Teacher Scheduling (Greedy Algorithm)

This task solves a resource optimization problem using a greedy strategy to cover a required set of university subjects.

### Selection Criteria:
1. **Maximum Coverage**: In each step, the algorithm selects the teacher who can cover the highest number of remaining subjects.
2. **Age Priority (Tie-breaker)**: If two teachers cover the same number of subjects, the youngest teacher is prioritized.

### Features:
* Implementation of a `Teacher` class to store profile data and teaching capabilities.
* Automatic handling of impossible scenarios where subjects cannot be fully covered by the available staff.

---

## 🛠️ Requirements & Usage

1. **Python 3.10+**
2. **Install Dependencies**:
   ```bash
   pip install matplotlib colorama
