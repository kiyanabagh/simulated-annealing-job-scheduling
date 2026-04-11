# Simulated Annealing for Job Scheduling

This project applies **Simulated Annealing (SA)** to minimize the **makespan** in a job scheduling problem. It was developed as part of an Artificial Intelligence assignment focused on optimization, scheduling, and heuristic search.

---

## Overview

The goal is to determine an optimal sequence of jobs that minimizes total completion time across multiple machines.

* Each job has multiple operations that must be executed in order
* Machines are assigned using:
  **machine = operation_index mod M**
* The same job sequence is used across all machines
* Objective: **minimize makespan (total completion time)**

---

## Features

* Simulated Annealing optimization over job permutations
* Brute-force solution for small instances (ground truth comparison)
* Random instance generation for scalability testing
* Performance comparison (baseline vs SA)
* Reproducible results using fixed random seed

---

## Project Structure

```text
simulated-annealing-job-scheduling/
│
├── src
│   └── main.py
├── report/
│   ├── PartA.pdf
│   └── PartB.pdf
├── README.md
```

---

## How to Run

Make sure you have Python 3 installed.

```bash
cd src
python3 main.py
```

---

## Experiments

### R3: Known Small Instance

* Jobs: 6
* Operations per job: 4
* Machines: 4
* Compared SA solution with brute-force optimal

### R4: Large Instance (More Machines)

* Jobs: 50
* Operations: 3
* Machines: 5
* Compared random baseline vs SA

### R5: Large Instance (More Operations)

* Jobs: 50
* Operations: 5
* Machines: 3
* Compared random baseline vs SA

---

## Results

* SA successfully found the optimal solution in the small instance
* SA improved makespan in larger instances compared to random baseline
* Performance depends on:

  * temperature schedule
  * number of iterations
  * neighbor function

---

## Parameters

* Initial temperature (T₀): 5000
* Cooling rate (α): 0.98
* Iterations per temperature: 300
* Random seed: 42

---

## Key Components

* `allocate_ops_to_machines` → builds schedule
* `compute_makespan` → evaluates solution
* `simulated_annealing` → optimization algorithm
* `brute_force_optimal` → exact solution for validation

---

## Notes

* The brute-force approach is only feasible for small instances (R3)
* SA provides scalable approximation for larger problems
* Results are reproducible due to fixed random seed

---

## Authors

* Kiyana Baghbadrani
* Breeana Page

---

## License

This project is for educational purposes.
