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

---

# **ASYNC PROGRAMMING - asyncio, async/await**

## **Concept - Async Programming kya hai?**

**Simple words mein:**
- **Synchronous (Normal)** - Ek kaam khatam ho, phir dusra shuru ho
- **Asynchronous** - Ek kaam wait kar raha hai (I/O operation), tab tak dusra kaam karo
- **asyncio** - Python ki library jo asynchronous programming enable karti hai
- **async/await** - Keywords jo async functions define karne ke liye use hote hain

**Example se samjho:**
```
Synchronous (Normal):
Task 1: Coffee banao (5 min wait) → Wait → Wait → Wait → Done
Task 2: Email check karo (2 min) → Shuru karo

Total time: 7 minutes

Asynchronous:
Task 1: Coffee start karo → Background mein bane (5 min)
Task 2: Email check karo (2 min) → Parallel mein
Coffee ready ho gayi

Total time: 5 minutes (Not 7!)
```

**Kyu use karte hain?**
1. **I/O bound tasks** ke liye perfect (API calls, file read/write, database queries)
2. **Multiple tasks simultaneously** without threads
3. **Better performance** - waiting time utilize karo
4. **Platform Engineering mein** - Multiple API calls, health checks, monitoring scripts

---

## **Synchronous vs Asynchronous - Clear Difference**

### **Synchronous Code (Normal)**
```python
import time

def task1():
    print("Task 1 started")
    time.sleep(2)  # 2 seconds wait (blocking)
    print("Task 1 completed")

def task2():
    print("Task 2 started")
    time.sleep(1)  # 1 second wait (blocking)
    print("Task 2 completed")

# Run synchronously
start = time.time()
task1()  # Pehle yeh complete ho
task2()  # Phir yeh shuru ho
end = time.time()

print(f"Total time: {end - start:.2f}s")
```

**Output:**
```
Task 1 started
Task 1 completed
Task 2 started
Task 2 completed
Total time: 3.00s  ← 2 + 1 = 3 seconds
```

---

### **Asynchronous Code (async/await)**
```python
import asyncio

async def task1():
    print("Task 1 started")
    await asyncio.sleep(2)  # Non-blocking wait
    print("Task 1 completed")

async def task2():
    print("Task 2 started")
    await asyncio.sleep(1)  # Non-blocking wait
    print("Task 2 completed")

# Run asynchronously
async def main():
    start = time.time()
    
    # Dono tasks parallel mein chalao
    await asyncio.gather(task1(), task2())
    
    end = time.time()
    print(f"Total time: {end - start:.2f}s")

# Run the async main function
asyncio.run(main())
```

**Output:**
```
Task 1 started
Task 2 started
Task 1 completed
Task 2 completed
Total time: 2.00s  ← Maximum of (2, 1) = 2 seconds!
```

**Difference samjhe?** Synchronous mein 3 seconds, Asynchronous mein 2 seconds!

---

## **Basic Syntax - async/await**

### **1. async function define karna**
```python
# Normal function
def normal_function():
    return "Hello"

# Async function (coroutine)
async def async_function():
    return "Hello"

# Async function call karne ke liye await chahiye
async def main():
    result = await async_function()
    print(result)

asyncio.run(main())
```

**Rules:**
- `async def` se function define karo → Yeh **coroutine** ban jayega
- Async function ko call karne ke liye `await` use karo
- `await` sirf async functions ke andar hi use ho sakta hai
- Program start karne ke liye `asyncio.run()` use karo

---

### **2. await keyword**
```python
import asyncio

async def fetch_data():
    print("Fetching data...")
    await asyncio.sleep(2)  # 2 seconds wait (non-blocking)
    print("Data fetched!")
    return {"data": "some data"}

async def main():
    # await - function complete hone ka wait karo
    result = await fetch_data()
    print(result)

asyncio.run(main())
```

**await kya karta hai?**
- Function ko pause kar deta hai
- Jab tak operation complete na ho, control dusre tasks ko de deta hai
- Complete hone ke baad wapas resume hota hai

---

## **Important asyncio Functions**

### **1. asyncio.gather() - Multiple tasks parallel mein**
```python
import asyncio

async def fetch_user(user_id):
    print(f"Fetching user {user_id}...")
    await asyncio.sleep(1)
    return f"User {user_id} data"

async def fetch_orders(user_id):
    print(f"Fetching orders for {user_id}...")
    await asyncio.sleep(2)
    return f"Orders for {user_id}"

async def main():
    # Dono parallel mein run honge
    user_data, orders = await asyncio.gather(
        fetch_user(101),
        fetch_orders(101)
    )
    
    print(user_data)
    print(orders)

asyncio.run(main())
```

**Output:**
```
Fetching user 101...
Fetching orders for 101...
User 101 data
Orders for 101
Time: ~2 seconds (not 3!)
```

---

### **2. asyncio.create_task() - Background mein task run karo**
```python
import asyncio

async def background_task():
    print("Background task started")
    await asyncio.sleep(3)
    print("Background task completed")

async def main_task():
    print("Main task started")
    await asyncio.sleep(1)
    print("Main task completed")

async def main():
    # Create task (background mein start ho jayega)
    bg_task = asyncio.create_task(background_task())
    
    # Main task run karo
    await main_task()
    
    # Background task complete hone ka wait karo
    await bg_task

asyncio.run(main())
```

**Output:**
```
Background task started
Main task started
Main task completed
Background task completed
```

---

### **3. asyncio.wait_for() - Timeout set karo**
```python
import asyncio

async def slow_operation():
    await asyncio.sleep(5)
    return "Done"

async def main():
    try:
        # 2 seconds mein complete ho jaye, warna timeout
        result = await asyncio.wait_for(slow_operation(), timeout=2)
        print(result)
    except asyncio.TimeoutError:
        print("Operation timed out!")

asyncio.run(main())
```

**Output:**
```
Operation timed out!
```

---

## **Real-World Examples - Platform Engineering**

### **Example 1: Multiple API Calls (Health Checks)**
```python
import asyncio
import aiohttp  # Async HTTP library
import time

async def check_service_health(service_name, url):
    """Service health check karo"""
    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(url, timeout=5) as response:
                status = "UP" if response.status == 200 else "DOWN"
                print(f"{service_name}: {status}")
                return {service_name: status}
        except Exception as e:
            print(f"{service_name}: DOWN (Error: {e})")
            return {service_name: "DOWN"}

async def monitor_services():
    """Multiple services ko parallel mein check karo"""
    services = [
        ("API Gateway", "https://api.example.com/health"),
        ("Auth Service", "https://auth.example.com/health"),
        ("Database", "https://db.example.com/health"),
        ("Cache", "https://cache.example.com/health"),
    ]
    
    # Sabhi health checks parallel mein
    tasks = [check_service_health(name, url) for name, url in services]
    results = await asyncio.gather(*tasks)
    
    return results

# Run
start = time.time()
results = asyncio.run(monitor_services())
end = time.time()

print(f"\nTotal time: {end - start:.2f}s")
# Agar synchronous hota: 4 services × 1s = 4s
# Async mein: ~1s (parallel execution)
```

---

### **Example 2: AWS EC2 Instances Fetch (Multiple Regions)**
```python
import asyncio
import boto3
from typing import List

async def get_ec2_instances(region: str):
    """Ek region ke EC2 instances fetch karo"""
    print(f"Fetching instances from {region}...")
    
    # Simulate API call (actual mein boto3 sync hai, but example ke liye)
    await asyncio.sleep(1)  # API call time
    
    # Mock data
    instances = [f"{region}-instance-{i}" for i in range(3)]
    print(f"{region}: Found {len(instances)} instances")
    return {region: instances}

async def get_all_instances(regions: List[str]):
    """Saare regions se parallel mein fetch karo"""
    tasks = [get_ec2_instances(region) for region in regions]
    results = await asyncio.gather(*tasks)
    
    # Combine results
    all_instances = {}
    for result in results:
        all_instances.update(result)
    
    return all_instances

# Usage
regions = ["us-east-1", "us-west-2", "eu-west-1", "ap-south-1"]
instances = asyncio.run(get_all_instances(regions))
print(f"\nTotal instances across regions: {instances}")
```

**Output:**
```
Fetching instances from us-east-1...
Fetching instances from us-west-2...
Fetching instances from eu-west-1...
Fetching instances from ap-south-1...
us-east-1: Found 3 instances
us-west-2: Found 3 instances
eu-west-1: Found 3 instances
ap-south-1: Found 3 instances

Total time: ~1s (not 4s!)
```

---

### **Example 3: Log File Processing (Multiple Files)**
```python
import asyncio
import aiofiles  # Async file I/O

async def process_log_file(filename):
    """Log file ko async read karo aur errors count karo"""
    print(f"Processing {filename}...")
    error_count = 0
    
    async with aiofiles.open(filename, 'r') as f:
        async for line in f:
            if "ERROR" in line:
                error_count += 1
    
    print(f"{filename}: {error_count} errors found")
    return {filename: error_count}

async def analyze_logs(log_files):
    """Multiple log files ko parallel mein process karo"""
    tasks = [process_log_file(file) for file in log_files]
    results = await asyncio.gather(*tasks)
    
    # Total errors
    total_errors = sum(list(result.values())[0] for result in results)
    print(f"\nTotal errors across all logs: {total_errors}")

# Usage
log_files = ["app1.log", "app2.log", "app3.log"]
asyncio.run(analyze_logs(log_files))
```


```text
*tasks is used to unpack the list of coroutines into separate positional arguments because asyncio.gather() does not accept a list directly.


tasks = list
*tasks = list unpacked
gather() needs individual awaitables
```


```python

def add(a, b, c):
    return a + b + c

nums = [1, 2, 3]

add(*nums)   # ✅ works
add(nums)    # ❌ error


```

---

### **Example 4: Retry Logic with Async**
```python
import asyncio

async def fetch_with_retry(url, max_retries=3):
    """API call with retry logic"""
    for attempt in range(1, max_retries + 1):
        try:
            print(f"Attempt {attempt}: Fetching {url}")
            
            # Simulate API call
            await asyncio.sleep(1)
            
            # Simulate random failure
            import random
            if random.random() < 0.7:
                raise Exception("Connection failed")
            
            print(f"Success on attempt {attempt}")
            return {"status": "success", "data": "some data"}
        
        except Exception as e:
            if attempt == max_retries:
                print(f"All retries failed for {url}")
                raise
            
            print(f"Attempt {attempt} failed. Retrying...")
            await asyncio.sleep(2)  # Wait before retry

# Usage
async def main():
    try:
        result = await fetch_with_retry("https://api.example.com")
        print(result)
    except Exception as e:
        print(f"Final error: {e}")

asyncio.run(main())
```

---

## **Common Patterns**

### **Pattern 1: Producer-Consumer**
```python
import asyncio

async def producer(queue):
    """Queue mein items add karo"""
    for i in range(5):
        print(f"Producing item {i}")
        await queue.put(i)
        await asyncio.sleep(0.5)
    
    await queue.put(None)  # Signal to stop

async def consumer(queue):
    """Queue se items consume karo"""
    while True:
        item = await queue.get()
        if item is None:
            break
        
        print(f"Consuming item {item}")
        await asyncio.sleep(1)

async def main():
    queue = asyncio.Queue()
    
    await asyncio.gather(
        producer(queue),
        consumer(queue)
    )

asyncio.run(main())
```

---

### **Pattern 2: Semaphore (Limit Concurrent Tasks)**
```python
import asyncio

async def limited_task(sem, task_id):
    """Semaphore se control karo kitne tasks parallel run karein"""
    async with sem:  # Maximum N tasks ek saath
        print(f"Task {task_id} started")
        await asyncio.sleep(2)
        print(f"Task {task_id} completed")

async def main():
    # Maximum 3 tasks parallel mein
    sem = asyncio.Semaphore(3)
    
    # 10 tasks banao
    tasks = [limited_task(sem, i) for i in range(10)]
    await asyncio.gather(*tasks)

asyncio.run(main())
```

**Output:** Ek baar mein sirf 3 tasks run honge, baaki wait karenge

---

## **Async vs Threading vs Multiprocessing**

| Type | Use Case | Example |
|------|----------|---------|
| **Async** | I/O bound (API, DB, files) | API calls, web scraping |
| **Threading** | I/O bound + GIL limitation | Multiple I/O operations |
| **Multiprocessing** | CPU bound (computation) | Image processing, ML training |

```python
# I/O bound → Use Async
async def fetch_data():
    await asyncio.sleep(1)  # Waiting for network

# CPU bound → Use Multiprocessing
def compute_heavy_task():
    return sum(i**2 for i in range(10000000))
```

---

## **Interview Questions**

### **Q1: async/await kab use kare?**
**Answer:**
- **I/O bound operations** - API calls, database queries, file operations
- **Multiple tasks** ko efficiently handle karna ho
- **CPU bound operations mein NO** - Use multiprocessing

---

### **Q2: asyncio.gather() vs asyncio.wait() mein difference?**

```python
# gather - Simple, results return karta hai
results = await asyncio.gather(task1(), task2(), task3())

# wait - More control, done/pending tasks
done, pending = await asyncio.wait([task1(), task2()], timeout=5)
```

**Answer:**
- `gather()` - Simple, sabhi results chahiye
- `wait()` - Advanced, timeout, partial results handle karne ho

---

### **Q3: await keyword ka kya role hai?**
**Answer:**
- Function ko **pause** kar deta hai
- Control dusre tasks ko de deta hai
- Operation complete hone par **resume** hota hai
- Sirf **async functions** ke andar use ho sakta hai

---

### **Q4: Async code ko synchronous code se call kar sakte hain?**

```python
# ❌ WRONG - await outside async function
def sync_function():
    result = await async_function()  # ERROR

# ✅ CORRECT
def sync_function():
    result = asyncio.run(async_function())  # OK
```

**Answer:** Haan, `asyncio.run()` use karke

---

## **Quick Summary**

| Concept | Explanation |
|---------|-------------|
| `async def` | Async function define karo |
| `await` | Result ka wait karo (non-blocking) |
| `asyncio.run()` | Async function execute karo |
| `asyncio.gather()` | Multiple tasks parallel mein |
| `asyncio.sleep()` | Non-blocking sleep |
| `asyncio.create_task()` | Background task start karo |

---

**Key Takeaway:** Async programming se **waiting time ko utilize** karo - Multiple I/O operations ko parallel mein efficiently handle karo!


