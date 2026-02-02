## What does *immutability* mean in Python?

**Definition**
An object is **immutable** if **its value cannot be changed after creation**.

* `int`, `float`, `bool`, `str`, `tuple` → **immutable**
* `list`, `dict`, `set` → **mutable**

Immutability means:

> Any “modification” creates a **new object**, not a change to the existing one.

---

## Your example: `num = 3; num += 4`

### Step-by-step (important)

```python
num = 3
```

* Python creates an **integer object `3`** in memory
* `num` **references** that object

```python
num += 4
```

What actually happens:

1. Python **does NOT modify** the integer `3`
2. Python **creates a new integer object `7`**
3. The variable `num` is **rebound** to reference `7`

✔️ The integer `3` **still exists in memory**
✔️ `num` now points to `7`

So your statement:

> “3 will be there in memory and num will now point to 7”

✅ **Exactly correct**

---

## Proof using `id()`

```python
num = 3
print(id(num))

num += 4
print(id(num))
```

* Two **different memory addresses**
* Confirms **new object creation**

---

## Why Python does this

* Immutability:

  * Makes objects **hashable**
  * Enables use as **dictionary keys**
  * Improves **thread safety**
* Python avoids accidental side effects

---

## Important interview clarification: `+=` is NOT always the same

### For immutable objects

```python
a = 3
a += 1   # creates new object
```

### For mutable objects

```python
lst = [1, 2]
lst += [3]   # modifies the same list
```

* `int +=` → **rebind**
* `list +=` → **in-place mutation**

Interviewers love this distinction.

---

## String example (very common question)

```python
s = "hi"
s += "!"
```

* `"hi"` is **not modified**
* New string `"hi!"` is created
* `s` now points to new object

---

## One-line interview answer

> Immutability means an object’s value cannot be changed after creation; operations like `num += 4` create a new object and rebind the variable, leaving the original object unchanged.
