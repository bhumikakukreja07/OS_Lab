def fcfs(processes):
    processes = sorted(processes, key=lambda x: x[1])
    time = 0
    result = []

    for pid, at, bt in processes:
        if time < at:
            time = at

        st = time
        ct = st + bt
        wt = st - at
        tat = ct - at

        result.append([pid, at, bt, st, ct, wt, tat])
        time = ct

    print("\nFCFS Scheduling")
    display(result)


def sjf(processes):
    n = len(processes)
    completed = []
    result = []
    time = 0

    while len(completed) < n:
        available = [
            p for p in processes
            if p[0] not in completed and p[1] <= time
        ]

        if not available:
            time = min(
                p[1] for p in processes
                if p[0] not in completed
            )
            continue

        available.sort(key=lambda x: (x[2], x[1], x[0]))
        pid, at, bt = available[0]

        st = time
        ct = st + bt
        wt = st - at
        tat = ct - at

        result.append([pid, at, bt, st, ct, wt, tat])

        time = ct
        completed.append(pid)

    print("\nNon-Preemptive SJF Scheduling")
    display(result)


def display(result):
    print("\nPID\tAT\tBT\tST\tCT\tWT\tTAT")

    total_wt = 0
    total_tat = 0

    for p in result:
        print(*p, sep="\t")
        total_wt += p[5]
        total_tat += p[6]

    n = len(result)

    print("\nAverage Waiting Time:", round(total_wt / n, 2))
    print("Average Turnaround Time:", round(total_tat / n, 2))

    print("\nGantt Chart:")
    for p in result:
        print("| P" + str(p[0]), end=" ")
    print("|")


n = int(input("Enter number of processes: "))

processes = []

for i in range(n):
    pid = int(input("Enter Process ID: "))
    at = int(input("Enter Arrival Time: "))
    bt = int(input("Enter Burst Time: "))

    processes.append([pid, at, bt])

fcfs(processes)
sjf(processes)