# 1. Introduction

A **Min-Heap** is a **complete binary tree** where the **minimum element is always at the root**.
Each parent node is **less than or equal to** its children.

Python’s `heapq` module implements a **min-heap by default**.

---

# 2. Properties & Characteristics

| Property             | Explanation                     |
| -------------------- | ------------------------------- |
| Complete binary tree | All levels filled except last   |
| Heap property        | Parent ≤ children               |
| Root element         | Always the minimum              |
| Array-based          | Stored as Python list           |
| Not fully sorted     | Only root is guaranteed minimum |

---

# 3. Representation & Initialization

### Index relationships

For index `i`:

* Parent → `(i - 1) // 2`
* Left child → `2*i + 1`
* Right child → `2*i + 2`

---

### Creating a min-heap

```python
import heapq

heap = []
heapq.heappush(heap, 5)
heapq.heappush(heap, 1)
heapq.heappush(heap, 3)
```

---

### Heapify an existing list

```python
arr = [4, 2, 7, 1]
heapq.heapify(arr)
```

**Time:** O(n)

---

# 4. Iteration Techniques

> Heap iteration does **not** give sorted order.

### Extract in sorted order

```python
while heap:
    print(heapq.heappop(heap))
```

### Peek minimum

```python
min_val = heap[0]
```

---

# 5. Common Operations

(Code + note + time complexity)

### Insert

```python
heapq.heappush(heap, x)
```

Note: Bubble-up operation.
**Time: O(log n)**

---

### Remove minimum

```python
x = heapq.heappop(heap)
```

Note: Root removed and heap restored.
**Time: O(log n)**

---

### Peek minimum

```python
heap[0]
```

**Time: O(1)**

---

### Push + Pop

```python
heapq.heappushpop(heap, x)
```

Note: Optimized combined operation.
**Time: O(log n)**

---

# 7. Internal Implementation Details

* Stored as **array-backed binary tree**
* Uses **sift-up** and **sift-down**
* No pointers, only index math
* `heapq` does **not** support max-heap natively

---

# 8. When to Use Min-Heap

Use when:

* You need the **smallest element quickly**
* Implementing **priority queues**
* Dijkstra, Prim, scheduling problems
* Finding **k smallest elements**

Avoid when:

* You need sorted output continuously
* You need fast lookup by value

---

# 9. Time Complexity Summary

| Operation  | Complexity |
| ---------- | ---------- |
| Heapify    | O(n)       |
| Insert     | O(log n)   |
| Remove min | O(log n)   |
| Peek       | O(1)       |

---

# 10. Interview Concepts

* Only root is ordered
* Heap ≠ sorted structure
* Heapify is O(n), not O(n log n)
* Better than sorting for dynamic data

---

# 11. Theoretical Interview Questions

**Q1:** Why is min-heap used in Dijkstra?
→ Always extracts the smallest distance efficiently.

**Q2:** Why search is O(n)?
→ No ordering between siblings.

---

---

# max_heap.md

# 1. Introduction

A **Max-Heap** is a **complete binary tree** where the **maximum element is always at the root**.
Python does **not** provide a native max-heap, but it can be implemented easily.

---

# 2. Properties & Characteristics

| Property             | Explanation              |
| -------------------- | ------------------------ |
| Complete binary tree | Same as min-heap         |
| Heap property        | Parent ≥ children        |
| Root element         | Always the maximum       |
| Python support       | Simulated using negation |

---

# 3. Implementation in Python

### Method 1: Negation Trick (Most Common)

```python
import heapq

heap = []
heapq.heappush(heap, -5)
heapq.heappush(heap, -1)
heapq.heappush(heap, -3)
```

### Extract max

```python
max_val = -heapq.heappop(heap)
```

---

### Method 2: Tuple-based (priority, value)

```python
heapq.heappush(heap, (-priority, value))
```

Used when value must be preserved.

---

# 4. Iteration Techniques

### Extract max elements

```python
while heap:
    print(-heapq.heappop(heap))
```

---

# 5. Common Operations

(Code + note + time complexity)

### Insert

```python
heapq.heappush(heap, -x)
```

**Time: O(log n)**

---

### Remove maximum

```python
max_val = -heapq.heappop(heap)
```

**Time: O(log n)**

---

### Peek maximum

```python
max_val = -heap[0]
```

**Time: O(1)**

---

# 7. Internal Implementation Details

* Internally still a **min-heap**
* Negation reverses comparison
* No additional memory overhead
* Index math unchanged

---

# 8. When to Use Max-Heap

Use when:

* Finding **largest elements**
* Implementing leaderboard / ranking
* Top-K largest problems
* Sliding window maximum (with heap)

Avoid when:

* Need stable ordering
* Frequent arbitrary deletions

---

# 9. Time Complexity Summary

| Operation  | Complexity |
| ---------- | ---------- |
| Heapify    | O(n)       |
| Insert     | O(log n)   |
| Remove max | O(log n)   |
| Peek       | O(1)       |

---

# 10. Interview Concepts

* Python lacks native max-heap
* Negation trick is standard
* Tuple-based heap supports complex priorities

---

# 11. Theoretical Interview Questions

**Q1:** Why doesn’t Python provide max-heap?
→ Min-heap is simpler; max-heap easily simulated.

**Q2:** Why negation works?
→ Reverses ordering while keeping heap invariant.
