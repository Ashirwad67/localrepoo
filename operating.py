from collections import deque
import os
def round_robin(processes, quantum):
    queue=deque(processes)
    time=0
    timeline=[]
    while queue:
        pid, burst= queue.popleft()
        if burst>quantum:
            event ={'pid':pid, 'start':time, 'duration':quantum,'type':'run'}
            timeline.append((event))
            queue.append((pid, burst - quantum))
            time+=quantum
        else:
            event={'pid':pid,'start':time,'duration':burst,'type':'finish'}
            timeline.append(event)
            time+=burst
    return timeline
if __name__=="__main__":
    processes=[('P1',20),('P2',10),('P3',5)]
    quantum=3
    schedule=round_robin(processes,quantum)
    print("Raw Timeline Data:")
    for event in schedule:
        print(event)
    print("\nGenerating a simple Gantt chart:")
    for event in schedule:
        print(f"Time {event['start']:3}to {event['start']+event['duration']:3}:{event['pid']}({event['type']})")
    total_time =schedule[-1]['start']+schedule[-1]['duration']
    print(f"\nTotal Scheduling time: {total_time}")