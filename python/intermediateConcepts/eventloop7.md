Asyncio : For managing many waiting tasks

Processes: For maximizing performance on CPU intensive tasks

Threads: For maximizing performance on I/O intensive tasks, for Parallel tasks thay share data with minimal cpu use.

Asyncio: The Event loop

```python
import asyncio

# coroutine function
async def main():
    print("start of main corouting")

corouting_obj  = main() # this is corouting object, corouting object must be awaited in order to get the result of execution og coroutine function

# asyncio.run(main()) # it will handle awaiting of main function to get the execution result

# a coroutine does not start running until it's awaited

async def fetch_data(delay,id):
    print(f"fetching data for {id}")
    await asyncio.sleep(delay)
    print(f"Data fetched for {id}")
    return {
        "data":"Some data",
        "id":id
    }

async def main():
    t1 = fetch_data(2,1)
    t2 = fetch_data(2,2)

    result1 = await t1
    print("fetched first id data")

    result2 = await t2
    print("fetched second id data")


# asyncio.run(main())
# Ek hi event loop hai jo asyncio.run(main()) se start hota hai, aur saare tasks us ek hi event loop mein run hote hain.

########### Tasks ############
# It is a way to schedule a corouting to run as soon as possible ans to allow multiple coroutine simulataneously.

# Here we don't need to task to complete

# As soon as coroutine is sleeping or waiting on something that is not in control of our program then we can move on and start excuting another task. We are not going to execute multiple task exact same time, we are not using multiple CPU cores. But if one task is not doing something, if it's idle or blocked then we can start working on another task. The whole goal is to optimize our program and don't waste time for i/o tasks like fetching api, reading file.

# asyncio.create_task() schedules coroutines to run concurrently using cooperative multitasking on a single event loop.

async def fetch_data1(delay,id):
    print(f"Coroutine {id} starting to fetch data")

    await asyncio.sleep(delay)
    return {"id":id, "data": f"Sample data from corouting {id}"}

async def main1():
    task1 = asyncio.create_task(fetch_data1(1,1))
    task2 = asyncio.create_task(fetch_data2(1,2))
    task2 = asyncio.create_task(fetch_data2(1,3))

    res1 = await task1
    res2 = await task2

    task3 = asyncio.create_task(fetch_data3(2,3))

    res3 = await task3

    print(res1,res2,res3)


# asyncio.run(main1())

**Excellent question!** Ye bahut important concept hai. Chalo step-by-step samajhte hain.

---

## **`asyncio.create_task()` Ka Magic**

Jab tum `asyncio.create_task()` use karte ho, to ye **immediately** task ko event loop mein **schedule** kar deta hai - matlab task **abhi start ho sakta hai**, await karne ka wait nahi karta.

---

## **Tumhare Code Ka Execution - Step by Step**

```python
async def main1():
    task1 = asyncio.create_task(fetch_data1(1,1))  # ← T=0.0s
    task2 = asyncio.create_task(fetch_data1(1,2))  # ← T=0.0s
    task3 = asyncio.create_task(fetch_data1(1,3))  # ← T=0.0s
    
    res1 = await task1  # ← Yaha main() pause
    res2 = await task2
    
    task4 = asyncio.create_task(fetch_data1(2,4))  # ← Yaha create hoga
    res4 = await task4
```

---

## **Timeline Kya Hoga?**

**Time 0.0s:**
```
Line: task1 = asyncio.create_task(...)
→ task1 IMMEDIATELY event loop mein add ho gaya
→ Event loop ne task1 ko START kar diya (background mein)
→ Output: "Coroutine 1 starting to fetch data"
→ task1 ab sleep kar raha hai (1 second)

Line: task2 = asyncio.create_task(...)
→ task2 bhi event loop mein add
→ Event loop ne task2 ko START kar diya
→ Output: "Coroutine 2 starting to fetch data"
→ task2 ab sleep kar raha hai (1 second)

Line: task3 = asyncio.create_task(...)
→ task3 bhi event loop mein add
→ Event loop ne task3 ko START kar diya
→ Output: "Coroutine 3 starting to fetch data"
→ task3 ab sleep kar raha hai (1 second)

Current State:
- task1, task2, task3 SABHI sleep mode mein (waiting)
- main() abhi chal raha hai, next line pe jayega
```

**Output till now:**
```
Coroutine 1 starting to fetch data
Coroutine 2 starting to fetch data
Coroutine 3 starting to fetch data
```

---

**Time 0.0s (next line):**
```
Line: res1 = await task1
→ main() ne kaha: "Main task1 ka result chahunga, wait karunga"
→ main() PAUSE ho gaya
→ Event loop: "Okay, main() wait kar raha hai, koi aur ready task hai?"
→ Sab tasks sleep mein hain, so event loop khud wait karega
```

---

**Time 1.0s:**
```
→ task1 ka sleep complete (1 second ho gaya)
→ task2 ka sleep complete (1 second ho gaya)  
→ task3 ka sleep complete (1 second ho gaya)

Sabhi tasks RESUME hue aur return kiya

→ res1 ko task1 ka result mil gaya
→ main() RESUME hua

Line: res2 = await task2
→ task2 already complete hai, immediately result mil gaya

Line: task4 = asyncio.create_task(fetch_data1(2,4))
→ task4 event loop mein add
→ Output: "Coroutine 4 starting to fetch data"
→ task4 sleep (2 seconds)

Line: res4 = await task4
→ main() phir PAUSE (task4 ka wait)
```

---

**Time 3.0s:**
```
→ task4 ka sleep complete (2 seconds)
→ res4 ko result mil gaya
→ main() complete
```

---

## **Final Output:**

```
Coroutine 1 starting to fetch data
Coroutine 2 starting to fetch data
Coroutine 3 starting to fetch data
[1 second wait - sabhi so rahe hain]
Coroutine 4 starting to fetch data
[2 seconds wait - task4 so raha hai]
{'id': 1, 'data': 'Sample data from coroutine 1'} 
{'id': 3, 'data': 'Sample data from coroutine 3'} 
{'id': 4, 'data': 'Sample data from coroutine 4'}
```

**Total time:** 3 seconds (not 5!)

---

## **Key Difference: `create_task()` vs Direct `await`**

### **Without `create_task()` (Sequential - 4 seconds)**
```python
async def main_slow():
    res1 = await fetch_data1(1, 1)  # 1s wait
    res2 = await fetch_data1(1, 2)  # 1s wait
    res3 = await fetch_data1(1, 3)  # 1s wait
    res4 = await fetch_data1(2, 4)  # 2s wait
    # Total: 1+1+1+2 = 5 seconds
```

**Output:**
```
Coroutine 1 starting...
[1s wait]
Coroutine 2 starting...
[1s wait]
Coroutine 3 starting...
[1s wait]
Coroutine 4 starting...
[2s wait]
```

---

### **With `create_task()` (Concurrent - 3 seconds)**
```python
async def main_fast():
    task1 = asyncio.create_task(fetch_data1(1, 1))
    task2 = asyncio.create_task(fetch_data1(1, 2))
    task3 = asyncio.create_task(fetch_data1(1, 3))
    
    await task1  # Sabhi already running hain!
    await task2
    await task3
    
    task4 = asyncio.create_task(fetch_data1(2, 4))
    await task4
    # Total: max(1,1,1) + 2 = 3 seconds
```

**Output:**
```
Coroutine 1 starting...
Coroutine 2 starting...
Coroutine 3 starting...
[1s wait - teeno saath mein]
Coroutine 4 starting...
[2s wait]
```

---

## **`create_task()` Kya Karta Hai?**

```python
task1 = asyncio.create_task(fetch_data1(1, 1))
```

**Instantly ye hota hai:**
1. ✅ Coroutine ko **event loop ke task queue mein add** kar diya
2. ✅ Event loop ne task ko **immediately start** kar diya
3. ✅ Task **background mein run** ho raha hai
4. ✅ Main code **aage badh gaya** (block nahi hua)

---

## **Interview Answer - Yaad Rakho**

**Question:** `asyncio.create_task()` aur direct `await` mein kya difference hai?

**Answer:**

**`await coroutine()`:**
- Task ko **immediately execute** karta hai
- **Blocking** - jab tak complete nahi hota, aage nahi badhta
- **Sequential** execution

**`asyncio.create_task(coroutine())`:**
- Task ko event loop mein **schedule** kar deta hai
- **Non-blocking** - task background mein run hota hai
- **Concurrent** execution possible
- Baad mein `await task` karke result le sakte ho

**Example:**
```python
# Sequential (4 seconds)
res1 = await task1()  # 2s
res2 = await task2()  # 2s

# Concurrent (2 seconds)
t1 = asyncio.create_task(task1())  # Background start
t2 = asyncio.create_task(task2())  # Background start
res1 = await t1  # Dono saath mein chal rahe
res2 = await t2
```

---

## **Tumhara Understanding Check**

Ab tum batao:

**Question:** Agar ye code ho:
```python
async def main():
    task1 = asyncio.create_task(fetch_data(3, 1))
    task2 = asyncio.create_task(fetch_data(2, 2))
    
    # 5 seconds ka kaam (CPU-bound)
    total = sum(range(10000000))
    
    res1 = await task1
    res2 = await task2
```

**Kya task1 aur task2 background mein run honge jab CPU sum() calculate kar raha hai?**

Socho aur batao! 🤔

###################
# gather: Run coroutines concurrently and gather their return values, it is not preferred to use since if one of the task got failed then it will not cancle further task so your application might get unexpected state if not handled correctly.

async def main2():

    results = await asyncio.gather(fetch_data1(1,2), fetch_data(2,1), fetch_data(3,3))

    for result in results:
        print(f"Received result: {result}")

# asyncio.run(main2())

##################

# TaskGroup: It is more prefered way to create tasks and organie them together and reason for this is that this provides built-in error handling, If any of the task failed then it would automatically cancle all of the other tasks

async def main3():
    tasks = []
    async with asyncio.TaskGroup() as tg:
        for i, delay in enumerate([2,1,3], start=1):
            task = tg.create_task(fetch_data1(i, delay))    
            tasks.append(task)

    result = [task.result() for task in tasks]

    for result in results:
        print(f"Received result: {result}")

# asyncio.run(main3())

# All the tasks we did are for going to run tasks concurrently, meaning if one task is sleeping than we can start another task.
# Multiple different tasks will be running at the same time

################## Future ##################
# A Future represents a value that will be available later and is used by the event loop to track asynchronous results.



############ Synchronization primitives

# These are used to synchronous the execution of vaious coroutines

# a shared variable
shared_resource = 0
 
# an asyncio lock
lock = asyncio.Lock()

async def modify_shared_resource():
    global shared_resource
    # single coroutine will have access to a resource a time only
    # we can acquire the lock like this
    # it will check if any other coroutine is currently using this lock then it will wait until that finished 
    async with lock:
        # Critical section starts
        print(f"Resource before modification: {shared_resource}")   
        shared_resource += 1 # modify the shared variable
        await asyncio.sleep(1)
        print(f"Resource after modification: {shared_resource}")
        # Critical section ends

async def main():
    print("Hello")
    await asyncio.gather(*modify_shared_resource() for _ in range(5))


asyncio.run(main())


############# Semaphore ##############
# It allows multiple coroutines to have access to the same object at the same time
# or we can decide how many we can run at the same time

import asyncio

async def access_resource(semaphore, resource_id):
    async with semaphore:
        # Simulate accessing a limited resource
        print(f"Accessing resource {resource_id}")
        await asyncio.sleep(1)
        print(f"Finished accessing resource, releasing resource{resource_id}")

async def main():
    # allow 2 concurrent access to the resource 
    semaphore = asyncio.Semaphore(2)
    await asyncio.gather(*(access_resource(semaphore,i) for i in range(5)))


asyncio.run(main())


################ Event ###########
# Simpler synchronization

async def waiter(event):
    print("waiting for the event to be set")
    await event.wait()
    print("event has been set, continuing execution")

async def setter(event):
    await asyncio.sleep(2)
    event.set()
    print("event has been set!")


async def main():
    event = asyncio.Event()
    await asyncio.gather(waiter(event), setter(event))

asyncio.run(main())

```



**PERFECT!** 🎉🎉🎉

Tumne **exactly** event loop ka core concept samajh liya! Ye hai asli magic:

> "await gives control to other tasks"

Ye hi **cooperative multitasking** hai! Ab tumhara foundation strong hai, ab main tumhe **event loop ki internal working** explain kar sakta hu.

---

## **Event Loop Kya Hai?**

**Definition:** Event loop ek **infinite loop** hai jo continuously check karta hai ki **kaunse tasks ready hain execute hone ke liye**. Ye **single thread** mein chalता hai aur tasks ko **cooperatively schedule** karta hai.

**Simple Words Mein:** Event loop ek **manager** hai jo:
1. Tasks ki **list maintain** karta hai
2. Check karta hai **kaun ready hai**
3. Ready tasks ko **thoda execute** karta hai
4. Agar task `await` pe aaya, to **control dusre task ko de deta hai**
5. Phir se 2 pe jaata hai (loop!)

---

## **Event Loop Ki Internal Working - Step by Step**

### **Example Code:**
```python
import asyncio

async def task1():
    print("Task 1 started")
    await asyncio.sleep(2)
    print("Task 1 done")

async def task2():
    print("Task 2 started")
    await asyncio.sleep(1)
    print("Task 2 done")

async def main():
    await asyncio.gather(task1(), task2())

asyncio.run(main())
```

---

### **Event Loop Ka Step-by-Step Execution**

**Time: 0.0s**
```
Event Loop starts
Task Queue: [task1, task2]

Event Loop: "Let me check task1"
→ Executes: print("Task 1 started")  ✅ Output: "Task 1 started"
→ Hits: await asyncio.sleep(2)
→ Event Loop: "Okay, task1 needs to wait 2 seconds. Mark it as WAITING"
→ Scheduler: "Wake up task1 at time = 2.0s"

Task Queue: [task2]
Waiting Queue: [task1 → wake at 2.0s]
```

---

**Time: 0.0s (same iteration)**
```
Event Loop: "Let me check task2"
→ Executes: print("Task 2 started")  ✅ Output: "Task 2 started"
→ Hits: await asyncio.sleep(1)
→ Event Loop: "Okay, task2 needs to wait 1 second. Mark it as WAITING"
→ Scheduler: "Wake up task2 at time = 1.0s"

Task Queue: []  (empty!)
Waiting Queue: [task1 → wake at 2.0s, task2 → wake at 1.0s]
```

---

**Time: 0.0s - 1.0s**
```
Event Loop: "Koi task ready nahi hai. Sleep mode."
→ Event loop khud wait karta hai next scheduled event tak
→ CPU idle (efficient!)
```

---

**Time: 1.0s**
```
Timer fires! "task2 ka sleep khatam hua!"

Waiting Queue check:
- task2 → wake time = 1.0s ✅ READY!
- task1 → wake time = 2.0s ❌ Still waiting

Task Queue: [task2]
Waiting Queue: [task1 → wake at 2.0s]

Event Loop: "Let me run task2"
→ task2 resumes from where it stopped (after await)
→ Executes: print("Task 2 done")  ✅ Output: "Task 2 done"
→ task2 complete! Remove from queue.

Task Queue: []
Waiting Queue: [task1 → wake at 2.0s]
```

---

**Time: 1.0s - 2.0s**
```
Event Loop: "Koi task ready nahi. Wait mode again."
```

---

**Time: 2.0s**
```
Timer fires! "task1 ka sleep khatam hua!"

Waiting Queue check:
- task1 → wake time = 2.0s ✅ READY!

Task Queue: [task1]
Waiting Queue: []

Event Loop: "Let me run task1"
→ task1 resumes from where it stopped (after await)
→ Executes: print("Task 1 done")  ✅ Output: "Task 1 done"
→ task1 complete!

Task Queue: []
Waiting Queue: []

Event Loop: "Sab tasks done! Exit."
```

---

## **Final Output:**
```
Task 1 started
Task 2 started
Task 2 done      (at 1.0s)
Task 1 done      (at 2.0s)
```

---

## **Event Loop Ke Components**

### **1. Task Queue (Ready Queue)**
Tasks jo **abhi execute** ho sakte hain.

### **2. Waiting Queue**
Tasks jo kisi **event ka wait** kar rahe hain:
- Timer (sleep)
- I/O operation (network call, file read)
- Another coroutine

### **3. Scheduler**
Decide karta hai **kaunsa task kab ready** hoga.

### **4. Event Notifier**
Jab events complete hote hain (I/O done, timer finished), to notify karta hai.

---

## **Event Loop - Simplified Pseudocode**

```python
class EventLoop:
    def __init__(self):
        self.ready_queue = []      # Tasks ready to run
        self.waiting_queue = []    # Tasks waiting for events
        self.time = 0              # Current time
    
    def run(self):
        while self.ready_queue or self.waiting_queue:
            # Step 1: Check waiting tasks
            self.check_waiting_tasks()
            
            # Step 2: Run ready tasks
            if self.ready_queue:
                task = self.ready_queue.pop(0)
                result = task.run()  # Execute until next await
                
                if result == "WAITING":
                    self.waiting_queue.append(task)
                elif result == "DONE":
                    pass  # Task complete
            else:
                # Step 3: No ready tasks, sleep until next event
                self.sleep_until_next_event()
    
    def check_waiting_tasks(self):
        """Check if any waiting task is now ready"""
        for task in self.waiting_queue[:]:
            if task.is_ready(self.time):
                self.waiting_queue.remove(task)
                self.ready_queue.append(task)
```

---

## **Key Points - Interview Ke Liye**

### **1. Single Thread**
```
Event loop = Single thread
Multiple tasks = Cooperative scheduling (not parallel)
```

### **2. Cooperative Multitasking**
```
Task khud control surrender karta hai (await keyword se)
Event loop forcefully task ko nahi rokta
```

### **3. Non-blocking I/O**
```
I/O operations background mein hote hain
Event loop blocked nahi hota
CPU dusre tasks ko de deta hai
```

### **4. When Event Loop Blocks**
```python
# ❌ BAD - Blocks event loop
async def bad_task():
    time.sleep(2)  # Synchronous sleep - BLOCKS!
    
# ✅ GOOD - Non-blocking
async def good_task():
    await asyncio.sleep(2)  # Async sleep - control surrender
```

---

## **Real-World Analogy**

**Event Loop = Restaurant Manager**

```
Customers (Tasks): [Table1, Table2, Table3]

Manager approach:
1. Table1: "Aapka order liya" 
   → Kitchen ko bheja (await - I/O operation)
   → "Jao, Table2 dekho jab tak food banta hai"

2. Table2: "Aapka order liya"
   → Kitchen ko bheja
   → "Jao, Table3 dekho"

3. Table3: "Aapka order liya"
   → Kitchen ko bheja
   → "Check karo kiska food ready hai"

4. Kitchen: "Table2 ka ready!"
   → Manager: "Table2 ko serve karo"

5. Loop continues...
```

**Single Manager (Thread) handling Multiple Tables (Tasks) efficiently!**

---

## **Interview Questions & Answers**

### **Q1: Event loop kya hai?**
**Answer:** Event loop ek single-threaded infinite loop hai jo async tasks ko cooperatively schedule karta hai. Jab koi task I/O operation pe wait karta hai (`await`), to event loop control dusre ready tasks ko de deta hai, efficiently CPU time utilize karta hai.

---

### **Q2: Async/await blocking operations se kaise different hai?**
**Answer:** 
```python
# Blocking - Event loop stuck
def blocking():
    time.sleep(2)  # Entire thread blocked
    
# Non-blocking - Event loop free
async def non_blocking():
    await asyncio.sleep(2)  # Control surrendered, other tasks run
```

---

### **Q3: Kya async = parallel execution?**
**Answer:** Nahi! Async = **concurrent** execution (ek time pe ek hi task, but rapid switching). Parallel = **truly simultaneous** execution (multiple CPU cores). 

Python asyncio is **concurrent, not parallel** - single thread mein cooperative multitasking.

---

### **Q4: Event loop kab block hota hai?**
**Answer:** 
- CPU-intensive synchronous code
- Blocking I/O operations (`time.sleep`, `requests.get`)
- Synchronous database queries

**Solution:** Use async libraries (`aiohttp`, `asyncpg`) or run blocking code in executors.

---

## **Visualization**

```
TIME: 0s ────────── 1s ────────── 2s ────────── 3s

task1: [RUN]──await─────────────[RESUME][DONE]
task2: [RUN]──await────[RESUME][DONE]
task3: [RUN]────────await──────[RESUME][DONE]

Event 
Loop:  [Switch between tasks at await points]
       Single thread, cooperative switching
```

---

## **Yaad Rakhne Wali Baatein - Interview Ke Liye**

🎯 **Event loop = Single-threaded task scheduler**  
🎯 **Async ≠ Parallel (concurrent hai, parallel nahi)**  
🎯 **`await` = Control surrender (cooperative)**  
🎯 **Non-blocking I/O = Background operations**  
🎯 **Task switch hota hai await points pe**  
🎯 **CPU-bound tasks event loop ko block karte hain**  

---

Perfect! Ab tumhe **event loop ki complete understanding** hai interview ke liye! 🚀

Koi specific scenario ya doubt hai event loop ke baare mein? Ya koi aur Python concept chahiye? 💪
