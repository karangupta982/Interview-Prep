# 1. Introduction

A **Priority Queue** is a data structure where **each element has a priority**, and elements are removed based on **priority order**, not insertion order.

* Higher priority element is served first
* If priorities are equal → FIFO order (implementation-dependent)

In Python, priority queues are implemented using:

* **`heapq`** (most common, fast, not thread-safe)
* **`queue.PriorityQueue`** (thread-safe)

---

# 2. Properties & Characteristics

| Property          | Explanation                 |
| ----------------- | --------------------------- |
| Priority-based    | Removal depends on priority |
| Not FIFO          | Order depends on priority   |
| Heap-backed       | Uses binary heap internally |
| Efficient         | Insert/remove in O(log n)   |
| Python default    | Min-priority queue          |
| Allows duplicates | Yes                         |

---

# 3. Syntax & Initialization

## Using `heapq` (recommended for DSA)

```python
import heapq
pq = []
```

Elements are pushed as:

```python
heapq.heappush(pq, (priority, value))
```

---

## Using `queue.PriorityQueue` (thread-safe)

```python
from queue import PriorityQueue
pq = PriorityQueue()
pq.put((priority, value))
```

---

# 4. Iteration Techniques

> Priority queues should **not** be iterated assuming sorted order.

### Pop elements by priority

```python
while pq:
    print(heapq.heappop(pq))
```

### Peek highest priority (min)

```python
pq[0]
```

---

# 5. Common Operations

(Code + short note + time complexity)

---

### Insert element

```python
heapq.heappush(pq, (priority, value))
```

Note: Maintains heap property.
**Time: O(log n)**

---

### Remove highest priority

```python
priority, value = heapq.heappop(pq)
```

Note: Removes smallest priority value.
**Time: O(log n)**

---

### Peek highest priority

```python
pq[0]
```

Note: Does not remove element.
**Time: O(1)**

---

### Push + Pop

```python
heapq.heappushpop(pq, (priority, value))
```

Note: Optimized combined operation.
**Time: O(log n)**

---

### Check empty

```python
len(pq) == 0
```

**Time: O(1)**

---

# 6. Handling Equal Priorities (Very Important)

### Problem

If priorities are equal and values are non-comparable, Python raises error.

### Solution: Add tie-breaker

```python
count = 0
heapq.heappush(pq, (priority, count, value))
count += 1
```

This ensures:

* Stable ordering
* No comparison error

---

# 7. Internal Implementation Details

* Implemented using **binary min-heap**
* Stored as list of tuples `(priority, value)`
* Comparison is done **left-to-right** in tuple
* No direct delete/update of arbitrary elements
* Thread-safe version uses locks (`PriorityQueue`)

---

# 8. When to Use Priority Queue

Use when:

* Tasks have priorities
* Scheduling jobs / CPU scheduling
* Dijkstra’s shortest path
* Top-K problems
* Event simulation systems

Avoid when:

* You need FIFO → use queue
* You need sorted data always → use sort
* You need random access → use list

---

# 9. Time Complexity Summary

| Operation | Complexity |
| --------- | ---------- |
| Insert    | O(log n)   |
| Remove    | O(log n)   |
| Peek      | O(1)       |
| Heapify   | O(n)       |

---

# 10. Interview Concepts

### Why priority queue uses heap?

Heap provides efficient min/max retrieval with log-time updates.

### Why tuple `(priority, value)`?

Python compares tuples lexicographically → priority first.

### Why Python priority queue is min-priority?

Min-heap is simpler and more general; max-priority is simulated.

### Difference between heap and priority queue?

Heap is a structure; priority queue is an **abstract concept** implemented using heap.

### Why no decrease-key operation?

Python heapq does not support direct key updates → push new entry instead.

---

# 11. Theoretical Interview Questions (with answers)

### Q1: How do you implement max priority queue in Python?

Use negative priority values.

```python
heapq.heappush(pq, (-priority, value))
```

---

### Q2: Why is priority queue faster than sorting repeatedly?

Because heap maintains order incrementally → O(log n) updates.

---

### Q3: Why can’t we delete arbitrary elements efficiently?

Heap structure does not support indexed deletion without reheapifying.

---

### Q4: What happens if two elements have same priority?

Python compares next tuple element → may error if non-comparable.

---

### Q5: When should `PriorityQueue` be used instead of `heapq`?

When thread safety is required.
