`async` / `await` define **coroutines** — but **not the old generator-style ones**.

Straight, interview-correct answer 👇

---

## Short answer

* `async def` → creates a **native coroutine**
* `await` → pauses that coroutine
* These are **modern coroutines**, different from `yield`-based coroutines

---

## Two types of coroutines in Python

### 1️⃣ Generator-based coroutines (OLD style)

```python
def coro():
    val = yield
```

* Uses `yield`
* Needs `next()` to prime
* Manual `.send()`
* Error-prone
* Mostly **legacy / educational**

---

### 2️⃣ Native coroutines (MODERN, preferred)

```python
async def coro():
    val = await something()
```

* Uses `async def` and `await`
* No `next()` / `.send()`
* Managed by **event loop**
* This is what Python means by **coroutines today**

---

## Key difference (interview table)

| Aspect        | Generator coroutine | Async coroutine |
| ------------- | ------------------- | --------------- |
| Defined by    | `def` + `yield`     | `async def`     |
| Pause keyword | `yield`             | `await`         |
| Resume by     | `.send()`           | event loop      |
| Scheduling    | Manual              | Automatic       |
| Used in       | Low-level demos     | Real async code |

---

## Important interview clarification

❌ `async/await` ≠ threads
❌ `async/await` ≠ parallelism

✔ Cooperative multitasking
✔ Single-threaded (usually)
✔ I/O concurrency
When execution reaches to await and it needs to I/O then control goes to other coroutine and when completed then control comes back to it in this way multiple tasks can run simulataneously with single thread.

---

## One-line interview answer (perfect)

> Yes, `async` and `await` define native coroutines in Python, which are a modern, safer replacement for generator-based coroutines and are managed by the event loop.

