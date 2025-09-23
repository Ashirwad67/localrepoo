from collections import deque
import os

def round_robin(processes, quantum):
    queue = deque(processes)
    time = 0
    timeline = []
    while queue:
        pid, burst = queue.popleft()
        if burst > quantum:
            event = {'pid': pid, 'start': time, 'duration': quantum, 'type': 'run'}
            timeline.append(event)      # record this time slice
            burst -= quantum            # subtract ONCE
            queue.append((pid, burst))  # requeue with remaining burst
            time += quantum
        else:
            event = {'pid': pid, 'start': time, 'duration': burst, 'type': 'finish'}
            timeline.append(event)
            time += burst
    return timeline

if __name__ == "__main__":
    processes = [('P1', 10), ('P2', 4), ('P3', 5)]
    quantum = 3
    schedule = round_robin(processes, quantum)   # use the SAME name everywhere

    print("Scheduling Timeline:")
    for event in schedule:
        print(event)

    print("\nGenerating a simple Gantt chart:")
    for event in schedule:
        print(f"Time {event['start']:3} to {event['start']+event['duration']:3} : {event['pid']} ({event['type']})")

    total_time = schedule[-1]['start'] + schedule[-1]['duration']
    print(f"\nTotal time taken: {total_time} units")