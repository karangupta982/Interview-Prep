# 1. Introduction

A **heap** is a **complete binary tree** that satisfies the **heap property**.

Types:

* **Min-Heap** → parent ≤ children
* **Max-Heap** → parent ≥ children

Python provides a built-in heap via the **`heapq` module**, which implements a **min-heap**.

Heaps are mainly used for **priority queues**, scheduling, top-k problems, and efficient min/max retrieval.

---

# 2. Properties & Characteristics

| Property                     | Explanation                            |
| ---------------------------- | -------------------------------------- |
| Complete binary tree         | All levels filled except possibly last |
| Heap property                | Parent follows min/max rule            |
| No ordering between siblings | Only parent–child relation             |
| Not sorted                   | Only root is guaranteed min/max        |
| Array-based                  | Implemented using lists                |
| Python default               | Min-heap only                          |

---

# 3. Representation & Initialization

### Heap as array (conceptual)

For index `i`:

* Parent → `(i - 1) // 2`
* Left child → `2*i + 1`
* Right child → `2*i + 2`

---

### Creating a heap

```python
import heapq

heap = []
heapq.heappush(heap, 3)
heapq.heappush(heap, 1)
heapq.heappush(heap, 5)
```

---

### Heapify existing list

```python
arr = [4, 1, 3, 2]
heapq.heapify(arr)
```

**Time:** O(n)

---

# 4. Iteration Techniques

> Heaps **should not be iterated assuming sorted order**.

### Pop elements in sorted order

```python
while heap:
    print(heapq.heappop(heap))
```

### Access smallest element

```python
min_elem = heap[0]
```

---

# 5. Common Operations

(Code + short note + time complexity)

---

### Insert (push)

```python
heapq.heappush(heap, x)
```

Note: Percolates element upward.
**Time: O(log n)**

---

### Remove min (pop)

```python
x = heapq.heappop(heap)
```

Note: Removes root and reheapifies.
**Time: O(log n)**

---

### Peek min

```python
x = heap[0]
```

Note: Access root only.
**Time: O(1)**

---

**Python does NOT have a built-in max-heap.**
It has a **min-heap** (`heapq`).
To make a **max-heap**, store **negative values**.

---

### Max-Heap using `heapq`

```python
import heapq

pq = []

heapq.heappush(pq, -10)
heapq.heappush(pq, -5)
heapq.heappush(pq, -20)

print(-heapq.heappop(pq))  # 20
print(-heapq.heappop(pq))  # 10
```

---

### Why this works

* `heapq` always pops the **smallest**
* Negative of largest = smallest number

---

### Max-Heap for tuples (priority, value)

```python
heapq.heappush(pq, (-priority, value))
```
---

### Push + Pop (optimized)

```python
heapq.heappushpop(heap, x)
```

Note: More efficient than push then pop.
**Time: O(log n)**

---

### Replace root

```python
heapq.heapreplace(heap, x)
```

Note: Pops then pushes in one operation.
**Time: O(log n)**

---

### Heap sort

```python
heapq.heapify(arr)
sorted_arr = [heapq.heappop(arr) for _ in range(len(arr))]
```

**Time:** O(n log n)

---

# 7. Internal Implementation Details

* Heap is stored as a **list (array)**.
* Tree structure is **implicit**, not explicit nodes.
* Reheapification uses **sift-up** and **sift-down**.
* Python’s `heapq` does **not** support max-heap directly.
* Heap operations rely on index arithmetic, not pointers.

---

## **Tree structure is implicit, not explicit nodes**

In Python heap:

* There are **NO node objects**
* No `left`, `right`, `parent` pointers

Heap is stored as a **plain list**.

```python
heap = [1, 3, 5, 7, 9]
```

This list **represents a tree automatically**.

Tree is **imaginary**, derived from indices.

---

## **Heap operations rely on index arithmetic, not pointers**

Parent / children are found using **index formulas**:

For index `i`:

```text
Parent     → (i - 1) // 2
Left child → 2*i + 1
Right child→ 2*i + 2
```

So Python:

* Calculates indices
* Swaps values in the list

No pointers, no nodes, no tree objects.

---

## **Reheapification uses sift-up and sift-down**

When heap property breaks, Python fixes it.

### **Sift-up** (used in `heappush`)

* New element added at the end
* Move it **up** until heap property holds

Example:

```
Insert 1
[3, 5, 7] → [3, 5, 7, 1]
sift-up → [1, 3, 7, 5]
```

---

### **Sift-down** (used in `heappop`)

* Root is removed
* Last element moves to root
* Move it **down** to correct position

Example:

```
Remove 1
[1, 3, 7, 5] → [5, 3, 7]
sift-down → [3, 5, 7]
```

---

# 8. When to Use This Data Structure

Use a heap when:

* You need fast access to minimum or maximum.
* You are solving **top-k**, **k-smallest/largest**, **median**, **priority scheduling** problems.
* Implementing Dijkstra, Prim, Huffman coding.

Avoid when:

* You need full sorted order → use sort.
* You need fast search by value → use set/dict.

---

# 9. Time Complexity Summary

| Operation  | Complexity |
| ---------- | ---------- |
| Heapify    | O(n)       |
| Insert     | O(log n)   |
| Remove min | O(log n)   |
| Peek       | O(1)       |
| Heap sort  | O(n log n) |

---

# 10. Interview Concepts

### Why is heapify O(n) and not O(n log n)?

Because most nodes are near the leaves and require little or no work.

### Why is heap not fully sorted?

Heap only guarantees ordering between parent and children.

### Why use heap instead of sorted list?

Heap gives faster insertion/removal for dynamic data.

### Why Python supports only min-heap?

Design simplicity; max-heap can be simulated easily.

### Why heap is preferred in priority queue?

Efficient insertion + extraction.

---

# 11. Theoretical Interview Questions (with answers)

### Q1: What is the difference between heap and BST?

Heap guarantees min/max at root; BST maintains sorted order.

### Q2: Why is searching in heap O(n)?

No ordering between siblings.

### Q3: How to build a max-heap in Python?

Insert negative values or store `(priority, value)` pairs.

### Q4: Why is heap useful in Dijkstra?

Efficiently retrieves minimum distance node.

### Q5: Can heap contain duplicate elements?

Yes, heaps allow duplicates.
