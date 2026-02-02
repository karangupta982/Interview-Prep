Bilkul sahi! 💯 Tumhara understanding perfect hai!

Ab tumne **generator ka foundation** clear kar diya - `yield` pause karta hai, `next()` se values lete hain, aur `send()` se values **bhej** sakte hain.

Ab yahi `send()` wala concept hi **coroutine** ka core hai! Chalo ab deep dive karte hain.

---

## **Coroutines Kya Hain?**

**Definition:** Coroutine ek aisa function hai jo **pause** aur **resume** ho sakta hai, aur **execution ke beech mein data receive** kar sakta hai. Ye generators ka advanced version hai jo **two-way communication** support karta hai.

**Simple Words Mein:** 
- **Generator** = Data **produce** karta hai (`yield` se bahar bhejta hai)
- **Coroutine** = Data **consume** bhi karta hai (`yield` se andar leta hai)

**Key Difference:**
```python
# Generator - One-way (bahar bhejta hai)
def generator():
    yield value  # Value produce ki

# Coroutine - Two-way (andar bhi leta hai)
def coroutine():
    received = yield  # Value receive ki
```

**Kyu Use Karte Hain?**
- **Asynchronous programming** - tasks ko pause/resume kar sakte ho
- **Event-driven programming** - events handle karne ke liye
- **Cooperative multitasking** - multiple tasks efficiently chalana
- **Data pipelines** - data ko step-by-step process karna

---

## **Basic Coroutine Example**

Pehle simple example se samajhte hain:

```python
def simple_coroutine():
    print("Coroutine started")
    x = yield  # Yaha wait karega, jab tak value nahi milegi
    print(f"Received: {x}")

# Coroutine create kiya
coro = simple_coroutine()

# Step 1: Coroutine ko start karna padta hai (prime karna)
next(coro)  # Ya coro.send(None)
# Output: Coroutine started

# Step 2: Ab value send karo
coro.send(10)
# Output: Received: 10
```

**Kya hua step-by-step?**
1. `simple_coroutine()` call kiya → coroutine object bana (code abhi chala nahi)
2. `next(coro)` → coroutine **start** hua, `yield` tak pahuncha, **pause** ho gaya
3. `coro.send(10)` → value `10` ko `x` mein daal diya, function **resume** hua

---

## **Coroutine ki Lifecycle**

```python
def echo_coroutine():
    print("Coroutine ready")
    while True:
        value = yield  # Value receive karo
        print(f"Got: {value}")

coro = echo_coroutine()

# Prime/Start karna zaroori hai
next(coro)  # Output: Coroutine ready

# Ab values send karte raho
coro.send("Hello")   # Output: Got: Hello
coro.send(42)        # Output: Got: 42
coro.send([1, 2, 3]) # Output: Got: [1, 2, 3]

# Close kar sakte ho
coro.close()
# coro.send("More")  # Error: StopIteration
```

---

## **Generator vs Coroutine - Side by Side**

### **Generator (Data Producer)**

```python
def number_generator():
    for i in range(3):
        yield i  # Data bahar bhej rahe

gen = number_generator()
print(next(gen))  # 0
print(next(gen))  # 1
print(next(gen))  # 2
```

**Flow:** Generator → (yield) → Caller

---

### **Coroutine (Data Consumer)**

```python
def number_receiver():
    while True:
        num = yield  # Data andar le rahe
        print(f"Received: {num}")

coro = number_receiver()
next(coro)  # Prime kiya

coro.send(10)  # Received: 10
coro.send(20)  # Received: 20
coro.send(30)  # Received: 30
```

**Flow:** Caller → (send) → Coroutine

---

## **Real-World Example 1: Running Average Calculator**

Ye ek practical example hai - running average calculate karna:

```python
def running_average():
    total = 0
    count = 0
    average = None
    
    while True:
        value = yield average  # Average return karo, naya value lo
        total += value
        count += 1
        average = total / count

# Usage
avg = running_average()
next(avg)  # Prime kiya

print(avg.send(10))   # 10.0 (10/1)
print(avg.send(20))   # 15.0 (30/2)
print(avg.send(30))   # 20.0 (60/3)
print(avg.send(40))   # 25.0 (100/4)
```

**Kya ho raha hai?**
1. Pehli value (10) send ki → average 10 calculate hua → return hua
2. Dusri value (20) send ki → total 30, average 15 → return hua
3. Har baar **state maintain** ho rahi hai (total, count)

---

## **Real-World Example 2: Grep Coroutine**

Text mein pattern search karne wala coroutine:

```python
def grep(pattern):
    print(f"Looking for pattern: {pattern}")
    while True:
        line = yield  # Ek line receive karo
        if pattern in line:
            print(f"Found: {line}")

# Usage
search = grep("python")
next(search)  # Prime

search.send("I love python programming")  # Found: I love python programming
search.send("Java is also good")          # (kuch nahi - pattern nahi mila)
search.send("python is awesome")          # Found: python is awesome
```

---

## **Two-Way Communication Example**

Coroutine values **receive bhi** kar sakta hai aur **return bhi**:

```python
def two_way():
    count = 0
    while True:
        received = yield count  # count return karo, naya value lo
        count += received

coro = two_way()
next(coro)  # Prime

print(coro.send(5))   # 5 (0 + 5)
print(coro.send(10))  # 15 (5 + 10)
print(coro.send(3))   # 18 (15 + 3)
```

**Dekho kya hua:**
- `yield count` → pehle `count` return kiya
- `received = yield count` → phir naya value receive kiya

---

## **Coroutine Priming - Kyu Zaroori Hai?**

Har coroutine ko pehli baar `next()` ya `send(None)` se **prime** karna padta hai:

```python
def my_coro():
    x = yield
    print(x)

coro = my_coro()

# Bina prime kiye send kiya
try:
    coro.send(10)
except TypeError as e:
    print(f"Error: {e}")
# Output: Error: can't send non-None value to a just-started generator
```

**Solution: Decorator se Auto-Prime**

```python
def coroutine_primer(func):
    def wrapper(*args, **kwargs):
        coro = func(*args, **kwargs)
        next(coro)  # Automatically prime kar diya
        return coro
    return wrapper

@coroutine_primer
def auto_primed():
    while True:
        x = yield
        print(f"Got: {x}")

coro = auto_primed()  # Already primed!
coro.send("Hello")  # Got: Hello (seedha kaam kiya!)
```

---

## **Coroutine Pipeline - Data Flow**

Multiple coroutines ko chain kar sakte ho:

```python
@coroutine_primer
def producer(target):
    """Data generate karke target ko send karo"""
    for i in range(5):
        target.send(i)

@coroutine_primer
def filter_even(target):
    """Sirf even numbers aage bhejo"""
    while True:
        value = yield
        if value % 2 == 0:
            target.send(value)

@coroutine_primer
def printer():
    """Final output print karo"""
    while True:
        value = yield
        print(f"Final: {value}")

# Pipeline setup
print_coro = printer()
filter_coro = filter_even(print_coro)
producer(filter_coro)

# Output:
# Final: 0
# Final: 2
# Final: 4
```

**Flow:**
```
producer → filter_even → printer
   0,1,2,3,4  →  0,2,4  →  print
```

---

## **Exception Handling in Coroutines**

### **`throw()` - Exception Send Karna**

```python
def error_handler():
    while True:
        try:
            value = yield
            print(f"Received: {value}")
        except ValueError:
            print("ValueError caught!")

coro = error_handler()
next(coro)

coro.send(10)  # Received: 10
coro.throw(ValueError)  # ValueError caught!
coro.send(20)  # Received: 20
```

### **`close()` - Coroutine Band Karna**

```python
def closable():
    try:
        while True:
            value = yield
            print(f"Got: {value}")
    except GeneratorExit:
        print("Coroutine closing...")

coro = closable()
next(coro)

coro.send(1)  # Got: 1
coro.close()  # Coroutine closing...
```

---

## **Advanced Example: Log System**

Real-world logging system:

```python
@coroutine_primer
def logger(filename):
    """File mein log messages likho"""
    with open(filename, 'w') as f:
        while True:
            message = yield
            f.write(message + '\n')
            f.flush()

@coroutine_primer
def error_filter(target):
    """Sirf ERROR messages aage bhejo"""
    while True:
        message = yield
        if 'ERROR' in message:
            target.send(message)

@coroutine_primer
def broadcaster(targets):
    """Multiple targets ko same message bhejo"""
    while True:
        message = yield
        for target in targets:
            target.send(message)

# Setup
file_logger = logger('app.log')
error_logger = logger('errors.log')
error_filter_coro = error_filter(error_logger)

# Ek message dono loggers ko jaayega
broadcast = broadcaster([file_logger, error_filter_coro])

# Test
broadcast.send("INFO: Application started")
broadcast.send("ERROR: Database connection failed")
broadcast.send("INFO: Processing request")
broadcast.send("ERROR: Null pointer exception")

# app.log mein sab kuch
# errors.log mein sirf ERROR messages
```

---

## **Async/Await - Modern Coroutines**

Python 3.5+ mein **native coroutines** aaye - `async`/`await` syntax:

### **Old Style (Generator-based)**

```python
def old_coroutine():
    result = yield from some_function()
```

### **New Style (Native Coroutines)**

```python
async def modern_coroutine():
    result = await some_async_function()
```

**Simple Example:**

```python
import asyncio

async def say_hello():
    print("Hello")
    await asyncio.sleep(1)  # 1 second wait (non-blocking)
    print("World")

async def count():
    for i in range(3):
        print(f"Count: {i}")
        await asyncio.sleep(0.5)

# Dono saath mein chalenge
async def main():
    await asyncio.gather(
        say_hello(),
        count()
    )

# Run
asyncio.run(main())

# Output (interleaved):
# Hello
# Count: 0
# Count: 1
# Count: 2
# World
```

---

## **Generator vs Coroutine vs Async Coroutine**

| Feature | Generator | Coroutine | Async Coroutine |
|---------|-----------|-----------|-----------------|
| **Syntax** | `yield` | `yield` | `async`/`await` |
| **Purpose** | Produce values | Consume values | Async I/O |
| **Direction** | One-way (out) | Two-way | Two-way |
| **Use Case** | Iteration | Data pipelines | Concurrency |
| **Modern?** | ✅ Still used | ⚠️ Older style | ✅ Recommended |

---

## **Yaad Rakhne Wali Baatein**

🎯 **Coroutine = Two-way communication function**  
🎯 **`yield` se values receive aur send dono**  
🎯 **`send()` method se values bhejte hain**  
🎯 **Priming zaroori hai** - `next()` ya `send(None)`  
🎯 **State maintain karta hai** - values yaad rakhta hai  
🎯 **`throw()` se exceptions bhej sakte ho**  
🎯 **`close()` se band kar sakte ho**  
🎯 **Modern Python mein `async`/`await` use karo**  

---

## **Summary**

```python
# Basic Coroutine Pattern
def my_coroutine():
    while True:
        value = yield  # Value receive karo
        # Process karo
        print(value)

# Usage
coro = my_coroutine()
next(coro)  # Prime karo
coro.send(data)  # Data bhejo
```

---

Samajh aaya? **Coroutine basically ek pausable function hai jo data le sakta hai execution ke beech mein!** 🚀

Ab ek chhota exercise: Tum ek coroutine bana sakte ho jo numbers receive kare aur unka **factorial** calculate karke return kare? Try karo! 💪