Bilkul! Chalo **Context Managers** ko detail mein samajhte hain.

---

## **Context Managers Kya Hain?**

**Definition:** Context Manager ek aisa mechanism hai jo **resources ko automatically manage** karta hai - matlab resources ko **open karna aur close karna automatically** handle karta hai. Ye ensure karta hai ki resources properly cleanup ho jaayein, chahe error aaye ya na aaye.

**Simple Words Mein:** Jab tum koi resource use karte ho (file, database connection, network socket), to use kholna padta hai aur kaam khatam hone ke baad **band bhi karna padta hai**. Context manager ye sab **automatically** kar deta hai.

**Key Symbol:** `with` keyword

**Kyu Use Karte Hain?**
- **Automatic cleanup** - resources properly close ho jaate hain
- **Exception safety** - error aane pe bhi cleanup hota hai
- **Clean code** - try-finally blocks likhne ki zaroorat nahi
- **Resource leaks prevent** karte hain

---

## **Problem Without Context Manager**

Pehle dekho **bina context manager** ke kya problem aati hai:

### **File Handling - Wrong Way**

```python
# File open kiya
file = open('data.txt', 'w')
file.write('Hello World')
# Agar yaha error aa gaya to?
file.close()  # Ye line kabhi execute nahi hogi!
```

**Problem:** Agar error aa gaya to file **close nahi hogi** - resource leak!

---

### **Better Way - try-finally (Lekin Complicated)**

```python
file = open('data.txt', 'w')
try:
    file.write('Hello World')
    # Koi bhi code jo error de sakta hai
finally:
    file.close()  # Ye zaroor chalega, error aaye ya na aaye
```

**Better hai, lekin:**
- Har baar try-finally likhna padega
- Code verbose (lengthy) ho gaya
- Readability kam hai

---

## **Solution: Context Manager with `with` Statement**

```python
with open('data.txt', 'w') as file:
    file.write('Hello World')
    # Koi bhi code
# File automatically close ho gayi yaha!
```

**Magic kya hua?**
1. `with` block start hote hi file open hui
2. Block ke andar kaam kiya
3. Block khatam hote hi **automatically file close** ho gayi
4. **Error aaye to bhi** file close hogi!

---

Ruko, tumhe ek sawal poochta hu pehle aage badhne se pehle:

**Question:** Tumhe lagta hai context manager sirf files ke liye hi kaam aata hai, ya aur bhi resources ko manage kar sakta hai? Kuch examples soch sakte ho jaha resources ko open-close karna padta hai?

---

Chalo main tumhe batata hu, phir aage badhte hain:

## **Context Manager Kaha-Kaha Use Hota Hai?**

### **1. File Operations**
```python
with open('file.txt', 'r') as f:
    data = f.read()
# File auto-close
```

### **2. Database Connections**
```python
with database.connect() as conn:
    conn.execute("SELECT * FROM users")
# Connection auto-close
```

### **3. Threading Locks**
```python
with lock:
    # Critical section - thread-safe code
    shared_resource.modify()
# Lock auto-release
```

### **4. Network Connections**
```python
with socket.create_connection(('localhost', 8080)) as sock:
    sock.send(b'data')
# Socket auto-close
```

---

## **Context Manager Kaise Kaam Karta Hai?**

Context manager do **special methods** use karta hai:

### **1. `__enter__()` - Setup Phase**
- `with` block **start** hote hi ye method call hota hai
- Resources ko **open/initialize** karta hai
- Return value `as` keyword ke baad wale variable mein jaata hai

### **2. `__exit__()` - Cleanup Phase**
- `with` block **khatam** hote hi ye method call hota hai
- Resources ko **close/cleanup** karta hai
- **Error aaye to bhi** ye method zaroor chalega

---

## **Custom Context Manager Banana**

Chalo khud ka context manager banate hain:

### **Example 1: Simple File Manager**

```python
class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    def __enter__(self):
        print(f"Opening file: {self.filename}")
        self.file = open(self.filename, self.mode)
        return self.file  # Ye 'as' ke baad milega
    
    def __exit__(self, exc_type, exc_value, exc_traceback):
        print(f"Closing file: {self.filename}")
        if self.file:
            self.file.close()
        # Return False matlab exception propagate hoga
        return False

# Usage
with FileManager('test.txt', 'w') as f:
    f.write('Hello from custom context manager!')
    print("File mein likh diya")

# Output:
# Opening file: test.txt
# File mein likh diya
# Closing file: test.txt
```

**Kya hua step-by-step:**
1. `with FileManager(...)` likha → `FileManager` object bana
2. `with` block start → `__enter__()` call hua → file open hui
3. `as f` → `__enter__()` ka return value (file object) `f` mein aaya
4. Block ke andar code chala
5. Block khatam → `__exit__()` call hua → file close hui

---

### **Example 2: Timer Context Manager**

```python
import time

class Timer:
    def __enter__(self):
        self.start = time.time()
        print("Timer started")
        return self
    
    def __exit__(self, exc_type, exc_value, exc_traceback):
        self.end = time.time()
        self.duration = self.end - self.start
        print(f"Timer stopped. Duration: {self.duration:.4f} seconds")
        return False

# Usage
with Timer():
    # Koi time-consuming operation
    total = sum(range(1000000))
    print("Calculation done")

# Output:
# Timer started
# Calculation done
# Timer stopped. Duration: 0.0234 seconds
```

---

### **Example 3: Database Connection Manager**

```python
class DatabaseConnection:
    def __init__(self, db_name):
        self.db_name = db_name
        self.connection = None
    
    def __enter__(self):
        print(f"Connecting to database: {self.db_name}")
        # Imagine ye actual database connection hai
        self.connection = f"Connection to {self.db_name}"
        return self.connection
    
    def __exit__(self, exc_type, exc_value, exc_traceback):
        print(f"Closing database connection: {self.db_name}")
        self.connection = None
        return False

# Usage
with DatabaseConnection('users_db') as conn:
    print(f"Using {conn}")
    # Database operations

# Output:
# Connecting to database: users_db
# Using Connection to users_db
# Closing database connection: users_db
```

---

## **`__exit__()` Method ke Parameters**

```python
def __exit__(self, exc_type, exc_value, exc_traceback):
    pass
```

**Ye teen parameters kya hain?**

1. **`exc_type`** - Exception ka type (agar error hua to)
2. **`exc_value`** - Exception ka actual value/message
3. **`exc_traceback`** - Traceback object

**Agar error nahi hua to:** Teeno `None` honge

---

### **Exception Handling in Context Manager**

```python
class ErrorHandler:
    def __enter__(self):
        print("Entering context")
        return self
    
    def __exit__(self, exc_type, exc_value, exc_traceback):
        if exc_type is not None:
            print(f"Error occurred: {exc_type.__name__}")
            print(f"Error message: {exc_value}")
            return True  # Exception suppress kar diya (handle ho gaya)
        print("No error occurred")
        return False

# Test 1: Bina error
print("--- Test 1: No Error ---")
with ErrorHandler():
    print("All good!")

# Output:
# Entering context
# All good!
# No error occurred

# Test 2: Error ke saath
print("\n--- Test 2: With Error ---")
with ErrorHandler():
    print("About to cause error")
    result = 10 / 0  # ZeroDivisionError

print("Program continued!")  # Ye chalega kyunki error suppress ho gaya

# Output:
# Entering context
# About to cause error
# Error occurred: ZeroDivisionError
# Error message: division by zero
# Program continued!
```

**Important:** 
- `return True` → Exception suppress (program crash nahi hoga)
- `return False` → Exception propagate (program crash hoga)

---

## **Contextlib Module - Easy Way**

Python ka built-in `contextlib` module context managers banana **aur bhi easy** banata hai.

### **Method 1: `@contextmanager` Decorator**

```python
from contextlib import contextmanager

@contextmanager
def file_manager(filename, mode):
    print(f"Opening {filename}")
    file = open(filename, mode)
    try:
        yield file  # Ye file 'as' ke baad milegi
    finally:
        print(f"Closing {filename}")
        file.close()

# Usage
with file_manager('test.txt', 'w') as f:
    f.write('Hello!')

# Output:
# Opening test.txt
# Closing test.txt
```

**Kya hua?**
- `yield` se pehle → `__enter__()` jaisa
- `yield` ke baad → `__exit__()` jaisa
- `finally` block → cleanup guarantee

---

### **Method 2: Timer with `@contextmanager`**

```python
from contextlib import contextmanager
import time

@contextmanager
def timer(name):
    start = time.time()
    print(f"{name}: Started")
    yield
    end = time.time()
    print(f"{name}: Finished in {end - start:.4f} seconds")

# Usage
with timer("Operation 1"):
    sum(range(1000000))

with timer("Operation 2"):
    [i**2 for i in range(100000)]

# Output:
# Operation 1: Started
# Operation 1: Finished in 0.0187 seconds
# Operation 2: Started
# Operation 2: Finished in 0.0234 seconds
```

---

## **Multiple Context Managers**

Ek saath multiple context managers use kar sakte ho:

```python
with open('input.txt', 'r') as infile, open('output.txt', 'w') as outfile:
    data = infile.read()
    outfile.write(data.upper())
# Dono files automatically close
```

---

## **Real-World Example: Directory Changer**

```python
import os
from contextlib import contextmanager

@contextmanager
def change_directory(path):
    original_dir = os.getcwd()
    print(f"Changing from {original_dir} to {path}")
    os.chdir(path)
    try:
        yield
    finally:
        print(f"Changing back to {original_dir}")
        os.chdir(original_dir)

# Usage
print(f"Current: {os.getcwd()}")

with change_directory('/tmp'):
    print(f"Inside context: {os.getcwd()}")
    # Work in /tmp

print(f"After context: {os.getcwd()}")

# Output:
# Current: /home/user
# Changing from /home/user to /tmp
# Inside context: /tmp
# Changing back to /home/user
# After context: /home/user
```

---

## **Context Manager vs Try-Finally**

### **Without Context Manager (Messy)**

```python
lock = threading.Lock()
lock.acquire()
try:
    # Critical section
    shared_data.modify()
finally:
    lock.release()
```

### **With Context Manager (Clean)**

```python
with lock:
    shared_data.modify()
# Lock automatically released
```

---

## **Yaad Rakhne Wali Baatein**

🎯 **Context Manager = Automatic resource management**  
🎯 **`with` keyword se use hota hai**  
🎯 **`__enter__()` - Setup, `__exit__()` - Cleanup**  
🎯 **Error aane pe bhi cleanup guaranteed**  
🎯 **`@contextmanager` decorator - easy way**  
🎯 **`yield` - setup aur cleanup ke beech mein**  
🎯 **Multiple context managers ek saath possible**  

---

## **Summary**

```python
# Manual way - Class based
class MyContext:
    def __enter__(self):
        # Setup
        return resource
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        # Cleanup
        return False

# Easy way - Decorator based
from contextlib import contextmanager

@contextmanager
def my_context():
    # Setup
    yield resource
    # Cleanup
```

---

Samajh aaya? **Context manager basically guarantee deta hai ki resources properly close honge, chahe kuch bhi ho!** 🎯

Ek chhota sa exercise try karo: Tum ek context manager bana sakte ho jo text ko **uppercase** mein convert karne ke pehle aur baad mein message print kare? Try karo, phir batao kya bana!