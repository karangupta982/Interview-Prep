# 1. Introduction

**Sorting** is the process of arranging elements in a specific order (ascending or descending).
Sorting is a fundamental operation used to optimize searching, grouping, comparison-based problems, and many algorithms.

Python provides **built-in sorting** as well as supports understanding of **classical sorting algorithms** for interviews.

---

# 2. Properties & Characteristics

| Property               | Explanation                             |
| ---------------------- | --------------------------------------- |
| Order-based            | Rearranges elements based on comparison |
| Comparison-based       | Most sorts compare elements             |
| In-place / Not         | Some modify original data               |
| Stable / Unstable      | Stability preserves relative order      |
| Time complexity varies | Depends on algorithm                    |

---

# 3. Python Built-in Sorting

### `sorted()` – returns new list

```python
arr = [3, 1, 4]
res = sorted(arr)
```

* Does **not** modify original list
* Works on any iterable
* **Stable**

**Time:** O(n log n)

---

### `list.sort()` – in-place

```python
arr.sort()
```

* Modifies original list
* Faster than `sorted()`
* **Stable**

**Time:** O(n log n)

---

### Sorting with `key`

```python
arr.sort(key=len)
sorted(words, key=lambda x: x[1])
```

Note: Key function applied once per element.
**Time:** O(n log n)

---

### Reverse sorting

```python
arr.sort(reverse=True)
```

---

# 4. Common Sorting Algorithms (Interview Focus)

---

## Bubble Sort

Repeatedly swaps adjacent elements if out of order.

```python
for i in range(n):
    for j in range(0, n - i - 1):
        if a[j] > a[j+1]:
            a[j], a[j+1] = a[j+1], a[j]
```

* **Stable**
* **In-place**

**Time:** O(n²)
**Space:** O(1)

---

## Selection Sort

Selects minimum element and places it at correct position.

```python
for i in range(n):
    min_idx = i
    for j in range(i+1, n):
        if a[j] < a[min_idx]:
            min_idx = j
    a[i], a[min_idx] = a[min_idx], a[i]
```

* **Not stable**
* **In-place**

**Time:** O(n²)
**Space:** O(1)

---

## Insertion Sort

Builds sorted array one element at a time.

```python
for i in range(1, n):
    key = a[i]
    j = i - 1
    while j >= 0 and a[j] > key:
        a[j+1] = a[j]
        j -= 1
    a[j+1] = key
```

* **Stable**
* **In-place**
* Best for nearly sorted data

**Time:** O(n²), best O(n)

---

## Merge Sort

Divide-and-conquer sorting algorithm.

```python
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
```

* **Stable**
* **Not in-place**

**Time:** O(n log n)
**Space:** O(n)

---

## Quick Sort

Partition-based divide-and-conquer.

```python
def quicksort(arr):
    if len(arr) <= 1:
        return arr
```

* **Not stable**
* Average fast

**Time:**

* Avg: O(n log n)
* Worst: O(n²)

---

## Heap Sort

Uses heap data structure.

```python
import heapq
heapq.heapify(arr)
sorted_arr = [heapq.heappop(arr) for _ in range(len(arr))]
```

* **Not stable**
* **In-place conceptually**

**Time:** O(n log n)

---

# 5. Stability in Sorting

A sorting algorithm is **stable** if it preserves the relative order of equal elements.

Example:

```python
[(1,'a'), (1,'b')] → stable keeps ('a') before ('b')
```

Python’s `sort()` and `sorted()` are **stable**.

---

# 6. Internal Implementation (TimSort)

Python uses **TimSort**:

* Hybrid of **Merge Sort + Insertion Sort**
* Optimized for real-world data
* Detects already sorted runs

Properties:

* **Stable**
* **O(n log n)** worst-case
* **O(n)** best-case

---

# 7. When to Use Which Sort

| Scenario               | Best Choice              |
| ---------------------- | ------------------------ |
| General purpose        | `sort()` / `sorted()`    |
| Nearly sorted data     | Insertion Sort / TimSort |
| Guaranteed performance | Merge Sort               |
| Memory constrained     | Heap Sort                |
| Interview explanation  | Quick Sort / Merge Sort  |

---

# 8. Time Complexity Summary

| Algorithm | Best       | Avg        | Worst      | Stable |
| --------- | ---------- | ---------- | ---------- | ------ |
| Bubble    | O(n)       | O(n²)      | O(n²)      | Yes    |
| Selection | O(n²)      | O(n²)      | O(n²)      | No     |
| Insertion | O(n)       | O(n²)      | O(n²)      | Yes    |
| Merge     | O(n log n) | O(n log n) | O(n log n) | Yes    |
| Quick     | O(n log n) | O(n log n) | O(n²)      | No     |
| Heap      | O(n log n) | O(n log n) | O(n log n) | No     |
| TimSort   | O(n)       | O(n log n) | O(n log n) | Yes    |

---

# 9. Interview Concepts

### Why is Python sort so fast?

Because TimSort exploits existing order and minimizes comparisons.

### Why is Quick Sort not stable?

Swapping across partitions disrupts relative order.

### Why is Merge Sort not in-place?

Requires auxiliary arrays for merging.

### Why avoid Bubble Sort?

Inefficient for large datasets.

### Why is stability important?

Important when sorting complex objects with multiple keys.

---

# 10. Theoretical Interview Questions (with answers)

### Q1: What sorting algorithm does Python use?

TimSort.

### Q2: Why is TimSort adaptive?

It adjusts based on existing order in data.

### Q3: Why is Heap Sort not stable?

Heap restructuring changes relative order.

### Q4: Which sorting algorithm is best for linked lists?

Merge Sort.

### Q5: Why does `key` improve performance?

Key is computed once per element, reducing comparisons.

