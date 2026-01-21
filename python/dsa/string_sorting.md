# 1. Introduction

**String sorting** means arranging strings or characters based on **lexicographical (dictionary) order**, length, frequency, or custom rules.

Python sorts strings based on **Unicode (ASCII-compatible) values** by default.

---

# 2. Default String Sorting (Lexicographical)

### Example

```python
words = ["banana", "apple", "cherry"]
words.sort()
```

**Output**

```python
['apple', 'banana', 'cherry']
```

### How it works

* Character-by-character comparison
* Uses Unicode values
* Shorter prefix comes first

**Time Complexity:** `O(n log n * k)`
(n = number of strings, k = average string length)

---

# 3. Sorting Characters in a String

### Using `sorted()`

```python
s = "dcba"
res = "".join(sorted(s))
```

**Output**

```python
'abcd'
```

* `sorted()` returns a list
* `join()` converts it back to string

**Time:** O(n log n)

---

# 4. Case Sensitivity in String Sorting

```python
words = ["apple", "Banana", "cherry"]
print(sorted(words))
```

**Output**

```python
['Banana', 'apple', 'cherry']
```

Reason:

* Uppercase letters come before lowercase in Unicode.

### Case-insensitive sort

```python
sorted(words, key=str.lower)
```

---

# 5. Sorting Strings by Length

```python
words.sort(key=len)
```

Descending:

```python
words.sort(key=len, reverse=True)
```
---

```python
words = ["apple", "kiwi", "banana", "fig"]
```

### How `key=len` works internally

Python **does NOT sort the strings directly**.
It first applies `len()` to each element.

```
apple  → len = 5
kiwi   → len = 4
banana → len = 6
fig    → len = 3
```

Python sorts using these values:

```
3, 4, 5, 6
```

So the list becomes:

```python
['fig', 'kiwi', 'apple', 'banana']
```

---

### Descending order

```python
words.sort(key=len, reverse=True)
```

Lengths:

```
banana(6), apple(5), kiwi(4), fig(3)
```

Result:

```python
['banana', 'apple', 'kiwi', 'fig']
```
---

**`key` is a function that transforms each element before sorting.**


**Time:** O(n log n)

---

# 6. Sorting Strings by Custom Key

### Sort by last character

```python
words.sort(key=lambda x: x[-1])
```

### Sort by number of vowels

```python
def vowel_count(s):
    return sum(ch in "aeiou" for ch in s)

words.sort(key=vowel_count)
```

**`lambda` is an anonymous (nameless) one-line function.**

---

### Normal function

```python
def square(x):
    return x * x
```

### Same thing using `lambda`

```python
square = lambda x: x * x
```

---

### Why it’s used

* Short
* One-line logic
* Used where a function is needed **temporarily**

Example in sorting:

```python
words.sort(key=lambda x: x[-1])
```

Means:

```python
def get_last_char(x):
    return x[-1]
```
---

# 7. Sorting Strings by Frequency (Common Interview)

### Sort characters by frequency

```python
s = "ttttrrrreeeee"
freq = [0]*26
for ch in s:
    freq[ord(ch) - ord('a')] += 1

res = "".join(sorted(s, key=lambda x: freq[x], reverse=True))
print("res: ",res)
```

**Output**

```python
res:  eeeeettttrrrr
```

---

# 8. Anagram Sorting (Interview Favorite)

### Sort characters inside words

```python
words = ["eat", "tea", "tan"]
res = ["".join(sorted(w)) for w in words]
```

### Step 1: Loop over each word

Equivalent to:

```python
for w in words:
```

Values of `w`:

```
"eat" → "tea" → "tan"
```

---

### Step 2: `sorted(w)`

`sorted()` converts the string into a **sorted list of characters**.

```python
sorted("eat") → ['a', 'e', 't']
sorted("tea") → ['a', 'e', 't']
sorted("tan") → ['a', 'n', 't']
```

---

### Step 3: `"".join(...)`

`join()` joins the list of characters back into a string.

```python
"".join(['a','e','t']) → "aet"
"".join(['a','e','t']) → "aet"
"".join(['a','n','t']) → "ant"
```

---

### Step 4: List comprehension collects results

Final list:

```python
res = ["aet", "aet", "ant"]
```

---

### Same code written normally

```python
res = []
for w in words:
    res.append("".join(sorted(w)))
```

---

### Group anagrams

```python
from collections import defaultdict

groups = defaultdict(list)
for word in words:
    key = "".join(sorted(word))
    groups[key].append(word)
```

**Exact meaning:**

`defaultdict(list)` is a dictionary that **automatically creates an empty list for a missing key**.

---

### Normal `dict` (problem)

```python
d = {}
d["a"].append(1)   # ❌ KeyError
```

---

### `defaultdict(list)` (solution)

```python
from collections import defaultdict

d = defaultdict(list)
d["a"].append(1)   # words now
```

Python internally does:

```python
d["a"] = []
d["a"].append(1)
```

---

### In your code

```python
groups = defaultdict(list)
```

Means:

* If `key` does not exist
* Python creates `groups[key] = []`
* Then `.append(word)` works

---

`defaultdict` works with **ANY callable**, not just `list`.

---

### Examples

```python
defaultdict(int)        # default value = 0
defaultdict(float)      # default value = 0.0
defaultdict(str)        # default value = ""
defaultdict(set)        # default value = empty set
defaultdict(dict)       # default value = empty dict
defaultdict(bool)       # default value = False
```

---

### Custom default

```python
def default_value():
    return 100

d = defaultdict(default_value)
```

---

# 9. Sorting Strings with Numbers

```python
arr = ["file2", "file10", "file1"]
print(sorted(arr))
```

**Output (lexicographical)**

```python
['file1', 'file10', 'file2']
```

### Natural sorting (interview-level)

```python
import re
sorted(arr, key=lambda x: int(re.search(r'\d+', x).group()))
```

---

# 10. When to Use Which Approach

| Scenario           | Technique               |
| ------------------ | ----------------------- |
| Alphabetical order | Default `sort()`        |
| Case-insensitive   | `key=str.lower`         |
| Length-based       | `key=len`               |
| Frequency-based    | `Counter + key`         |
| Anagrams           | `sorted(string)` as key |
| Numeric suffix     | Custom key / regex      |

---

# 11. Interview Concepts

### Why is string sorting slower than integer sorting?

Because each comparison may involve multiple characters → O(k) per comparison.

### Why is `sorted()` preferred for strings?

It is stable, optimized (TimSort), and works on any iterable.

### Why does Python use Unicode order?

To support international characters consistently.

### How to optimize string sorting?

* Use `key` instead of custom comparators
* Precompute keys

---

# 12. Theoretical Interview Questions (with answers)

### Q1: What is lexicographical order?

Dictionary-like ordering based on character comparison.

### Q2: Why does `"Zebra"` come before `"apple"`?

Uppercase letters have smaller Unicode values.

### Q3: How to sort strings ignoring case?

Use `key=str.lower`.

### Q4: How to sort strings by frequency?

Use `Counter` with custom key.

### Q5: Why does string sorting take `O(n log n * k)` time?

Each comparison may scan up to `k` characters.
