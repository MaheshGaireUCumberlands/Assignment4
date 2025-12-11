# priority_queue.py

class Task:
    def __init__(self, task_id, priority, arrival_time):
        self.task_id = task_id
        self.priority = priority
        self.arrival_time = arrival_time

    def __lt__(self, other):
        return self.priority < other.priority  # For max-heap, reverse comparison

class PriorityQueue:
    def __init__(self):
        self.heap = []

    def _heapify_up(self, index):
        parent = (index - 1) // 2
        if index > 0 and self.heap[index].priority > self.heap[parent].priority:
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            self._heapify_up(parent)

    def _heapify_down(self, index):
        n = len(self.heap)
        largest = index
        left = 2 * index + 1
        right = 2 * index + 2

        if left < n and self.heap[left].priority > self.heap[largest].priority:
            largest = left
        if right < n and self.heap[right].priority > self.heap[largest].priority:
            largest = right
        if largest != index:
            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            self._heapify_down(largest)

    def insert(self, task):
        self.heap.append(task)
        self._heapify_up(len(self.heap)-1)

    def extract_max(self):
        if not self.heap:
            return None
        max_task = self.heap[0]
        self.heap[0] = self.heap[-1]
        self.heap.pop()
        self._heapify_down(0)
        return max_task

    def increase_key(self, index, new_priority):
        self.heap[index].priority = new_priority
        self._heapify_up(index)

    def is_empty(self):
        return len(self.heap) == 0

if __name__ == "__main__":
    pq = PriorityQueue()
    tasks = [Task(1, 5, 0), Task(2, 3, 1), Task(3, 8, 2)]
    for t in tasks:
        pq.insert(t)
    while not pq.is_empty():
        t = pq.extract_max()
        print(f"Task {t.task_id} with priority {t.priority} executed")

