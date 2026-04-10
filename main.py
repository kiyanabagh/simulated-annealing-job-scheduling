import random
import math
import itertools

# -------------------------------
# R1: allocate ops to machines
# -------------------------------
def allocate_ops_to_machines(job_sequence, proc_times, M):
    J = len(job_sequence)
    N = len(proc_times[0])

    machine_available = [0] * M
    job_available = [0] * J
    schedule = []
    for j in job_sequence:
        for o in range(N):
            machine = o % M
            p = proc_times[j][o]

            start = max(job_available[j], machine_available[machine])
            end = start + p

            job_available[j] = end
            machine_available[machine] = end
            schedule.append((j, o, machine, start, end))
    return schedule


# -------------------------------
# R2: compute makespan
# -------------------------------
def compute_makespan(schedule):
    max_end_time = 0
    for entry in schedule:
        if entry[4] > max_end_time:
            max_end_time = entry[4]
    return max_end_time


# -------------------------------
# Neighbor: swap
# -------------------------------
def swap_neighbor(sequence):
    i, j = random.sample(range(len(sequence)), 2)
    new_seq = sequence[:]
    new_seq[i], new_seq[j] = new_seq[j], new_seq[i]
    return new_seq


# -------------------------------
# Simulated Annealing
# -------------------------------
def simulated_annealing(initial_seq, proc_times, M):
    current = initial_seq[:]
    current_cost = compute_makespan(allocate_ops_to_machines(current, proc_times, M))

    best = current[:]
    best_cost = current_cost

    T = 5000          # increase
    alpha = 0.98      # slower cooling

    while T > 1:
        for _ in range(300):   # more iterations
            neighbor = swap_neighbor(current)
            neighbor_cost = compute_makespan(allocate_ops_to_machines(neighbor, proc_times, M))

            delta = neighbor_cost - current_cost

            if delta < 0 or random.random() < math.exp(-delta / T):
                current = neighbor
                current_cost = neighbor_cost

                if current_cost < best_cost:
                    best = current[:]
                    best_cost = current_cost

        T *= alpha

    return best, best_cost


# -------------------------------
# Brute force (R3 requirement)
# -------------------------------
def brute_force_optimal(proc_times, M):
    J = len(proc_times)

    best_cost = float('inf')
    best_seq = None

    for perm in itertools.permutations(range(J)):
        cost = compute_makespan(allocate_ops_to_machines(list(perm), proc_times, M))

        if cost < best_cost:
            best_cost = cost
            best_seq = perm

    return list(best_seq), best_cost


# -------------------------------
# MAIN (R3 execution)
# -------------------------------
if __name__ == "__main__":
    random.seed(42)

    proc_times = [
    [5, 2, 7, 4],
    [3, 6, 2, 5],
    [4, 5, 3, 6],
    [2, 4, 6, 3],
    [7, 3, 5, 2],
    [6, 7, 4, 5]
    ]

    M = 4
    J = 6

    initial_sequence = list(range(J))

    # Run SA
    best_seq, best_cost = simulated_annealing(initial_sequence, proc_times, M)

    # Run brute force
    opt_seq, opt_cost = brute_force_optimal(proc_times, M)

    print("SA sequence:", best_seq)
    print("SA makespan:", best_cost)

    print("Optimal sequence:", opt_seq)
    print("Optimal makespan:", opt_cost)

    print("Gap:", best_cost - opt_cost)


    # -------------------------------
    # R4: Random Large Instance
    # -------------------------------
    def generate_instance(J, N, low=5, high=50):
        return [[random.randint(low, high) for _ in range(N)] for _ in range(J)]


    print("\n--- R4 ---")

    # Fix seed for reproducibility
    random.seed(42)

    J = 50
    N = 3
    M = 5

    # Generate random processing times
    proc_times = generate_instance(J, N)

    # Create random initial sequence
    initial_sequence = list(range(J))
    random.shuffle(initial_sequence)

    # Compute initial makespan
    initial_cost = compute_makespan(allocate_ops_to_machines(initial_sequence, proc_times, M))

    # Run Simulated Annealing
    best_seq, best_cost = simulated_annealing(initial_sequence, proc_times, M)

    # Compute improvement
    improvement = ((initial_cost - best_cost) / initial_cost) * 100

    # Print results
    print("Initial makespan:", initial_cost)
    print("SA makespan:", best_cost)
    print("Improvement (%):", round(improvement, 2))


    # -------------------------------
    # R5: Random Large Instance
    # -------------------------------
    def generate_instance(J, N, low=5, high=50):
        return [[random.randint(low, high) for _ in range(N)] for _ in range(J)]


    print("\n--- R5 ---")

    # Fix seed for reproducibility
    random.seed(42)

    J = 50
    N = 5
    M = 3

    # Generate random processing times
    proc_times = generate_instance(J, N)

    # Create random initial sequence
    initial_sequence = list(range(J))
    random.shuffle(initial_sequence)

    # Compute initial makespan
    initial_cost = compute_makespan(allocate_ops_to_machines(initial_sequence, proc_times, M))

    # Run Simulated Annealing
    best_seq, best_cost = simulated_annealing(initial_sequence, proc_times, M)

    # Compute improvement
    improvement = ((initial_cost - best_cost) / initial_cost) * 100

    # Print results
    print("Initial makespan:", initial_cost)
    print("SA makespan:", best_cost)
    print("Improvement (%):", round(improvement, 2))