# 1. Introduction

A **SortedDict** is a **key–value mapping** where **keys are always kept in sorted order**.
It is the Python equivalent of **C++ `std::map`**.

Python does **not** provide a built-in sorted map, so `SortedDict` is available via the **`sortedcontainers`** library.

Internally, `SortedDict` maintains keys in sorted order using **balanced tree–like structures**, enabling efficient operations.

---

# 2. Properties & Characteristics

| Property               | Explanation                          |
| ---------------------- | ------------------------------------ |
| Sorted by key          | Keys are always in ascending order   |
| Dynamic                | Maintains order during insert/delete |
| Logarithmic operations | Insert, delete, search → O(log n)    |
| Hash + tree based      | Combines dict + sorted structure     |
| Not built-in           | External library                     |
| Stable ordering        | No re-sorting required               |

---

# 3. Installation

```bash
pip install sortedcontainers
```

---

# 4. Syntax & Initialization

```python
from sortedcontainers import SortedDict

sd = SortedDict()
sd[3] = "c"
sd[1] = "a"
sd[2] = "b"
```

### Output order

```python
print(sd)
# SortedDict({1: 'a', 2: 'b', 3: 'c'})
```

Keys are **automatically sorted**.

---

# 5. Iteration Techniques

### Iterate keys (sorted)

```python
for k in sd:
    print(k)
```

### Iterate values

```python
for v in sd.values():
    print(v)
```

### Iterate key–value pairs

```python
for k, v in sd.items():
    print(k, v)
```

---

# 6. Common Operations

(Code + short note + time complexity)

---

### Insert / Update

```python
sd[key] = value
```

Note: Inserted in correct sorted position.
**Time: O(log n)**

---

### Access by key

```python
value = sd[key]
```

**Time: O(log n)**

---

### Delete key

```python
del sd[key]
```

**Time: O(log n)**

---

### Pop smallest / largest key

```python
sd.popitem(index=0)    # smallest key
sd.popitem(index=-1)   # largest key
```

**Time: O(log n)**

---

### Get smallest / largest key

```python
min_key = sd.peekitem(0)
max_key = sd.peekitem(-1)
```

**Time: O(1)**

---

### Range queries (very powerful)

```python
sd.irange(2, 5)       # keys between 2 and 5
```

**Time: O(log n + k)**

---

# 7. Internal Implementation Details

* Uses **SortedList** internally to store keys
* Maintains a mapping from key → value
* SortedList is implemented using **block-based balanced structures**
* Avoids full re-sorting (`n log n`) on each insert
* Incremental maintenance of sorted order

---

# 8. When to Use SortedDict

Use when:

* You need **keys always sorted**
* Implementing ordered maps like C++ `map`
* Performing **range queries**
* Repeated min/max access
* Maintaining time-series or ranking data

Avoid when:

* Only need fast lookup → use dict
* Ordering is not required
* External dependency not allowed

---

# 9. Time Complexity Summary

| Operation   | Complexity   |
| ----------- | ------------ |
| Insert      | O(log n)     |
| Delete      | O(log n)     |
| Search      | O(log n)     |
| Min / Max   | O(1)         |
| Range query | O(log n + k) |
| Iteration   | O(n)         |

---

# 10. Interview Concepts

### Why SortedDict is better than sorting dict repeatedly?

Because it maintains order incrementally → avoids O(n log n) re-sorts.

### Is SortedDict better than dict?

No — dict is faster for lookup (O(1)). SortedDict trades speed for ordering.

### Why is SortedDict not built into Python?

Python’s core philosophy favors simplicity and hash-based dicts; advanced structures live in ecosystem libraries.

### Is SortedDict equivalent to C++ `map`?

Yes — conceptually and operationally.

---

# 11. Theoretical Interview Questions (with answers)

### Q1: What is the time complexity advantage of SortedDict?

Avoids repeated sorting; operations are O(log n).

### Q2: Why not use heap instead?

Heap only gives min/max, not full ordered traversal or efficient deletes.

### Q3: Does SortedDict allow duplicate keys?

No, keys are unique like dict.

### Q4: What happens internally on insertion?

Key is placed in correct sorted position using balanced structure logic.

### Q5: When would SortedDict outperform dict?

When frequent sorted iteration or range queries are required.

---

## ✅ Interview one-liner

> “Python doesn’t have a built-in sorted map like C++ `map`, but `SortedDict` from `sortedcontainers` provides the same behavior with O(log n) operations.”
