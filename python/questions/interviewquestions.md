https://devinterview.io/questions/web-and-mobile-development/python-interview-questionsv

## 1. What are the key features of Python?
```text
Python is a versatile and popular programming language known for its simplicity, elegant syntax, and a vast ecosystem of libraries. Let’s look at some of the key features that make Python stand out.

Key Features of Python
1. Interpreted and Interactive
Python uses an interpreter, allowing developers to run code line-by-line, making it ideal for rapid prototyping and debugging.

2. Easy to Learn and Read
Python’s clean, readable syntax, often resembling plain English, reduces the cognitive load for beginners and experienced developers alike.

3. Cross-Platform Compatibility
Python is versatile, running on various platforms, such as Windows, Linux, and macOS, without requiring platform-specific modifications.

4. Modular and Scalable
Developers can organize their code into modular packages and reusabale functions.

5. Rich Library Ecosystem
The Python Package Index (PyPI) hosts over 260,000 libraries, providing solutions for tasks ranging from web development to data analytics.

6. Exceptionally Versatile
From web applications to scientific computing, Python is equally proficient in diverse domains.

7. Memory Management
Python seamlessly allocates and manages memory, shielding developers from low-level tasks, such as memory deallocation.

8. Dynamically Typed
Python infers the data type of a variable during execution, easing the declartion and manipulation of variables.

9. Object-Oriented
Python supports object-oriented paradigms, where everything is an object, offering attributes and methods to manipulate data.

10. Extensible
With its C-language API, developers can integrate performance-critical tasks and existing C modules with Python.
```

---

## 2. How is Python executed?

``` text
Python source code is processed through various steps before it can be executed. Let’s explore the key stages in this process.

Compilation & Interpretation
Python code goes through both compilation and interpretation.

Bytecode Compilation: High-level Python code is transformed into low-level bytecode by the Python interpreter with the help of a compiler. Bytecode is a set of instructions that Python’s virtual machine (PVM) can understand and execute.

On-the-fly Interpretation: The PVM reads and executes bytecode instructions in a step-by-step manner.

This dual approach known as “compile and then interpret” is what sets Python (and certain other languages) apart.

Bytecode versus Machine Code Execution
While some programming languages compile directly to machine code, Python compiles to bytecode. This bytecode is then executed by the Python virtual machine. This extra step of bytecode execution can make Python slower in certain use-cases when compared to languages that compile directly to machine code.

The advantage, however, is that bytecode is platform-independent. A Python program can be run on any machine with a compatible PVM, ensuring cross-platform support.

Source Code to Bytecode: Compilation Steps
Lexical Analysis: The source code is broken down into tokens, identifying characters and symbols for Python to understand.
Syntax Parsing: Tokens are structured into a parse tree to establish the code’s syntax and grammar.
Semantic Analysis: Code is analyzed for its meaning and context, ensuring it’s logically sound.
Bytecode Generation: Based on the previous steps, bytecode instructions are created.
Just-In-Time (JIT) Compilation
While Python typically uses a combination of interpretation and compilation, JIT boosts efficiency by selectively compiling parts of the program that are frequently used or could benefit from optimization.

JIT compiles sections of the program to machine code on-the-fly. This direct machine code generation for frequently executed parts can significantly speed up those segments, blurring the line between traditional interpreters and compilers.

Code Example: Disassembly of Bytecode
import dis

def example_func():
    return 15 * 20

# Disassemble to view bytecode instructions
dis.dis(example_func)
Disassembling code using Python’s dis module can reveal the underlying bytecode instructions that the PVM executes. Here’s the disassembled output for the above code:

  4           0 LOAD_CONST               2 (300)
              2 RETURN_VALUE

```

---

## 3. What is PEP 8 and why is it important?

```text
PEP 8 is a style guide for Python code that promotes code consistency, readability, and maintainability. It’s named after Python Enhancement Proposal (PEP), the mechanism used to propose and standardize changes to the Python language.

PEP 8 is not a set-in-stone rule book, but it provides general guidelines that help developers across the Python community write code that’s visually consistent and thus easier to understand.

Key Design Principles
PEP 8 emphasizes:

Readability: Code should be easy to read and understand, even by someone who didn’t write it.
Consistency: Codebase should adhere to a predictable style so there’s little cognitive load in reading or making changes.
One Way to Do It: Instead of offering multiple ways to write the same construct, PEP 8 advocates for a single, idiomatic style.
Base Rules
Indentation: Use 4 spaces for each level of logical indentation.
Line Length: Keep lines of code limited to 79 characters. This number is a guideline; longer lines are acceptable in certain contexts.
Blank Lines: Use them to separate logical sections but not excessively.
Naming Styles
Class Names: Prefer CamelCase.
Function and Variable Names: Use lowercase_with_underscores.
Module Names: Keep them short and in lowercase.
Documentation
Use triple quotes for documentation strings.
Comments should be on their own line and explain the reason for the following code block.
Whitespace Usage
Operators: Surround them with a single space.
Commas: Follow them with a space.
Example: Directory Walker
Here is the PEP8 compliant code:
```

```python
import os

def walk_directory(path):
    for dirpath, dirnames, filenames in os.walk(path):
        for filename in filenames:
            file_path = os.path.join(dirpath, filename)
            print(file_path)

walk_directory('/path/to/directory')

```

---

## 4. How is memory allocation and garbage collection is handled in python?

```text

In Python, both memory allocation and garbage collection are handled discretely.

Memory Allocation
The “heap” is the pool of memory for storing objects. The Python memory manager allocates and deallocates this space as needed.

In latest Python versions, the obmalloc system is responsible for small object allocations. This system preallocates small and medium-sized memory blocks to manage frequently created small objects.

The allocator abstracts the system-level memory management, employing memory management libraries like Glibc to interact with the operating system.

Larger blocks of memory are primarily obtained directly from the operating system.

Stack and Heap separation is joined by “Pool Allocator” for internal use.

Garbage Collection
Python employs a method called reference counting along with a cycle-detecting garbage collector.

Reference Counting
Every object has a reference count. When an object’s count drops to zero, it is immediately deallocated.

This mechanism is swift, often releasing objects instantly without the need for garbage collection.

However, it can be insufficient in handling circular references.

Cycle-Detecting Garbage Collector
Python has a separate garbage collector that periodically identifies and deals with circular references.

This is, however, a more time-consuming process and is invoked less frequently than reference counting.

Memory Management in Python vs. C
Python handles memory management quite differently from languages like C or C++:

In Python, the developer isn’t directly responsible for memory allocations or deallocations, reducing the likelihood of memory-related bugs.

The memory manager in Python is what’s known as a “general-purpose memory manager” that can be slower than the dedicated memory managers of C or C++ in certain contexts.

Python, especially due to the existence of a garbage collector, might have memory overhead compared to C or C++ where manual memory management often results in minimal overhead is one of the factors that might contribute to Python’s sometimes slower performance.

The level of memory efficiency isn’t as high as that of C or C++. This is because Python is designed to be convenient and easy to use, often at the expense of some performance optimization.

```

---

## 5. What are built-in data types in python?

```text

Python offers numerous built-in data types that provide varying functionalities and utilities.

Immutable Data Types
1. int
Represents a whole number, such as 42 or -10.

2. float
Represents a decimal number, like 3.14 or -0.01.

3. complex
Comprises a real and an imaginary part, like 3 + 4j.

4. bool
Represents a boolean value, True or False.

5. str
A sequence of unicode characters enclosed within quotes.

6. tuple
An ordered collection of items, often heterogeneous, enclosed within parentheses.

7. frozenset
A set of unique, immutable objects, similar to sets, enclosed within curly braces.

8. bytes
Represents a group of 8-bit bytes, often used with binary data, enclosed within brackets.

9. bytearray
Resembles the ‘bytes’ type but allows mutable changes.

10. NoneType
Indicates the absence of a value.

Mutable Data Types
1. list
A versatile ordered collection that can contain different data types and offers dynamic sizing, enclosed within square brackets.

2. set
Represents a unique set of objects and is characterized by curly braces.

3. dict
A versatile key-value paired collection enclosed within braces.

4. memoryview
Points to the memory used by another object, aiding efficient viewing and manipulation of data.

5. array
Offers storage for a specified type of data, similar to lists but with dedicated built-in functionalities.

6. deque
A double-ended queue distinguished by optimized insertion and removal operations from both its ends.

7. object
The base object from which all classes inherit.

8. types.SimpleNamespace
Grants the capability to assign attributes to it.

9. types.ModuleType
Represents a module body containing attributes.

10. types.FunctionType
Defines a particular kind of function.

```

---

## 7. What are the difference between list and tuple?

```text

Lists and Tuples in Python share many similarities, such as being sequences and supporting indexing.

However, these data structures differ in key ways:

Key Distinctions
Mutability: Lists are mutable, allowing you to add, remove, or modify elements after creation. Tuples, once created, are immutable.

Performance: Lists are generally slower than tuples, most apparent in tasks like iteration and function calls.

Syntax: Lists are defined with square brackets [], whereas tuples use parentheses ().

```

---

## 8. What is the difference between == and is operator in python?

```text

Both the == and is operators in Python are used for comparison, but they function differently.

The == operator checks for value equality.
The is operator, on the other hand, validates object identity,
In Python, every object is unique, identifiable by its memory address. The is operator uses this memory address to check if two objects are the same, indicating they both point to the exact same instance in memory.

is: Compares the memory address or identity of two objects.
==: Compares the content or value of two objects.
While is is primarily used for None checks, it’s generally advisable to use == for most other comparisons.

Tips for Using Operators
==: Use for equality comparisons, like when comparing numeric or string values.
is: Use for comparing membership or when dealing with singletons like None.

```

---

## 9. How does a python function work?

```text

Python functions are the building blocks of code organization, often serving predefined tasks within modules and scripts. They enable reusability, modularity, and encapsulation.

Key Components
Function Signature: Denoted by the def keyword, it includes the function name, parameters, and an optional return type.
Function Body: This section carries the core logic, often comprising conditional checks, loops, and method invocations.
Return Statement: The function’s output is determined by this statement. When None is specified, the function returns by default.
Local Variables: These variables are scoped to the function and are only accessible within it.
Execution Process
When a function is called:

Stack Allocation: A stack frame, also known as an activation record, is created to manage the function’s execution. This frame contains details like the function’s parameters, local variables, and instruction pointer.

Parameter Binding: The arguments passed during the function call are bound to the respective parameters defined in the function header.

Function Execution: Control is transferred to the function body. The statements in the body are executed in a sequential manner until the function hits a return statement or the end of the function body.

Return: If a return statement is encountered, the function evaluates the expression following the return and hands the value back to the caller. The stack frame of the function is then popped from the call stack.

Post Execution: If there’s no return statement, or if the function ends without evaluating any return statement, None is implicitly returned.

Local Variable Scope
Function Parameters: These are a precursor to local variables and are instantiated with the values passed during function invocation.
Local Variables: Created using an assignment statement inside the function and cease to exist when the function execution ends.
Nested Scopes: In functions within functions (closures), non-local variables - those defined in the enclosing function - are accessible but not modifiable by the inner function, without using the nonlocal keyword.
Global Visibility
If a variable is not defined within a function, the Python runtime will look for it in the global scope. This behavior enables functions to access and even modify global variables.

Avoiding Side Effects
Functions offer a level of encapsulation, potentially reducing side effects by ensuring that data and variables are managed within a controlled environment. Such containment can help enhance the robustness and predictability of a codebase. As a best practice, minimizing the reliance on global variables can lead to more maintainable, reusable, and testable code.

```

---

## 10. Explain *args, **kwargs in python.

```text
In Python, *args and **kwargs are often used to pass a variable number of arguments to a function.

*args collects a variable number of positional arguments into a tuple, while **kwargs does the same for keyword arguments into a dictionary.

The asterisk (*) tells Python to put any remaining positional arguments it receives into a tuple.

The double asterisk (**) is used to capture keyword arguments and their values into a dictionary.

```


## 11. What is a module and package in python?

### Module

* A **module** is **any single Python file** (`.py`)
* Example:

  ```text
  math_utils.py
  ```
* Import:

  ```python
  import math_utils
  ```

---

### Package

* A **package** is a **directory containing `__init__.py`**
* Example:

  ```text
  mypkg/
    __init__.py
    utils.py
  ```
* Import:

  ```python
  from mypkg import utils
  ```

  ### Why do we create packages in Python? (Interview-ready, exact)

We create **packages** in Python to **organize related modules into a logical structure**, making large codebases easier to **manage, reuse, and scale**.

---

## Main reasons

1. **Code organization**

   * Groups related functionality together
   * Avoids dumping everything in one file

2. **Namespace management**

   * Prevents **name collisions** between modules
   * Same module name can exist in different packages

3. **Scalability**

   * Makes large applications maintainable
   * Enables clean project structure

4. **Reusability**

   * Packages can be reused across projects
   * Can be published and installed (`pip install`)

5. **Access control**

   * `__init__.py` can control what is exposed
   * Clean public API for the package

6. **Modular development**

   * Different teams can work on different packages independently

---

### One-line interview answer

> Packages are created in Python to logically group related modules, manage namespaces, improve maintainability, and enable scalable and reusable code organization.


---

### Important modern clarification (Python ≥ 3.3)

* `__init__.py` is **not strictly required**
* Such folders are called **namespace packages**
* Still, **most projects include `__init__.py`** for clarity and compatibility

---

### One-line interview answer

> A module is a single Python file, and a package is a directory that groups modules, traditionally identified by the presence of an `__init__.py` file.

---

## 12. How do we share global variable across modules?

### Sharing global variables across modules in Python

**Correct way (recommended): use a separate module**

```python
# config.py
counter = 0
```

```python
# a.py
import config
config.counter += 1
```

```python
# b.py
import config
print(config.counter)
```

* The module is imported **once**
* All modules share the **same module-level state**

---

### Important rules

* `import config` → shared object
* `from config import counter` → ❌ creates a local copy (no sharing)
* Changes must be done via `config.counter`

---

### One-line interview answer

> Global variables are shared across modules by defining them in a separate module and importing that module wherever needed, since Python loads a module only once.

---

## 13. What is the use of if __name__ == '__main__':

* `__name__` is a **built-in variable** in every Python module.
* It stores **how the module is being executed**.

---

### Values of `__name__`

* When a file is **run directly**:

  ```text
  __name__ == "__main__"
  ```

* When a file is **imported as a module**:

  ```text
  __name__ == "module_name"
  ```

---

### Purpose of `if __name__ == "__main__":`

* Ensures code runs **only when the file is executed directly**
* Prevents execution when the file is **imported**

---

### Example

```python
# file: test.py
def func():
    print("Hello")

if __name__ == "__main__":
    func()
```

* `python test.py` → prints `Hello`
* `import test` → nothing runs

---

### Why it is used

* Separate **reusable code** from **script-specific code**
* Avoid side effects during imports
* Common for:

  * Test code
  * CLI entry points

---

### One-line interview answer

> `__name__` indicates how a module is executed, and the `if __name__ == "__main__"` block ensures code runs only when the file is executed directly, not when imported.

---

## 14. What are python namespace?

### Python Namespace

**Namespace kya hota hai?**
Namespace ek **mapping hoti hai name → object**, jo decide karti hai ki variable **kahan se resolve hoga**.

---

### Types of namespaces

1. **Built-in** – `print`, `len`
2. **Global** – module level variables
3. **Local** – function ke andar
4. **Enclosing** – outer function ke variables

---

### Scope rule (LEGB)

Python names ko is order me dhundta hai:
**Local → Enclosing → Global → Built-in**

---

### One-line interview answer

> Python namespace names aur objects ke beech mapping hoti hai, aur variable lookup LEGB rule follow karta hai.

---

## 15. What are generators in python and how do we use them?

### Generators in Python (Hinglish, interview-ready)

**Generator kya hota hai?**
Generator ek **special function** hota hai jo values **ek-ek karke generate** karta hai, poora data memory me store nahi karta.

---

### Kaise kaam karta hai

* `yield` keyword use hota hai
* Function **pause hota hai**, state yaad rakhta hai
* Next value `next()` call pe milti hai

---

### Example

```python
def gen():
    yield 1
    yield 2
    yield 3

g = gen()
print(next(g))  # 1
print(next(g))  # 2
```

---

### Generator vs Normal function

* Normal function → `return` → memory me poora data
* Generator → `yield` → **lazy evaluation**

---

### Generator expression

```python
g = (x*x for x in range(5))
```

---

### Use cases

* Large data processing
* Streaming data
* Memory-efficient loops

---

### One-line interview answer

> Generator Python ka aisa function hota hai jo `yield` use karke values ko ek-ek karke produce karta hai, bina poora data memory me load kiye.

---

## 16. Decorators (Hinglish, short & interview-ready)

**Decorator kya hota hai?**
Decorator ek **function** hota hai jo **dusre function ke behavior ko modify / extend** karta hai **bina uska code change kiye**.

* Ye ek **wrapper function** hota hai
* `@` syntax use hota hai

---

### Kyun use karte hain?

* Extra functionality add karni ho (without touching original function)
* **Code reusability**
* Common tasks:

  * Logging
  * Timing
  * Authentication / Authorization
  * Validation

---

### Core idea (important)

Python me **functions objects hote hain**, isliye:

* Functions ko arguments me pass kar sakte hain
* Functions ko return kar sakte hain
  👉 Isi concept par decorators kaam karte hain

---

### Basic example

```python
def my_decorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper

@my_decorator
def say_hello():
    print("Hello")
```

Call:

```python
say_hello()
```

Output:

```
Before function
Hello
After function
```

---

### Internally kya hota hai

```python
say_hello = my_decorator(say_hello)
```

---

### One-line interview answer

> Decorator ek function hota hai jo kisi function ke behavior ko bina uska code change kiye extend karta hai, usually `@` syntax ke through.

```text
Common Use Cases
Authorization and Authentication: Control user access.
Logging: Record function calls and their parameters.
Caching: Store previous function results for quick access.
Validation: Verify input parameters or function output.
Task Scheduling: Execute a function at a specific time or on an event.
Counting and Profiling: Keep track of the number of function calls and their execution time.
```

---

### 7. Python me Concurrency kaise implement karte hain? (Hinglish, concise)

Python me concurrency **multiple tasks ko overlapping way me execute** karne ke liye hoti hai.

---

### Main ways

#### 1. **Threading**

* Module: `threading`
* Best for: **I/O-bound tasks**
* Limitation: **GIL** (CPU-bound me benefit nahi)

```python
from threading import Thread
Thread(target=task).start()
```

---

#### 2. **Multiprocessing**

* Module: `multiprocessing`
* Best for: **CPU-bound tasks**
* Har process ka apna Python interpreter

```python
from multiprocessing import Process
Process(target=task).start()
```

---

#### 3. **Async / Await (AsyncIO)**

* Module: `asyncio`
* Best for: **high-concurrency I/O**
* Single thread, **event loop** based

```python
async def task():
    await asyncio.sleep(1)
```

---

#### 4. **Concurrent.futures**

* High-level API
* `ThreadPoolExecutor` (I/O)
* `ProcessPoolExecutor` (CPU)

```python
from concurrent.futures import ThreadPoolExecutor
```

---

### One-line interview answer

> Python me concurrency threading, multiprocessing, aur async/await ke through implement hoti hai, jahan I/O-bound tasks ke liye threads/async aur CPU-bound tasks ke liye multiprocessing use hota hai.

---

### Threading vs Async/Await vs Multiprocessing (Hinglish, crystal clear)

---

### 1. Threading — **kab aur kyun**

**Threading kya hai?**

* Same **process** ke andar multiple threads
* Memory **shared hoti hai**

**Kab use karein?**

* **I/O-bound tasks** (network, file, DB calls)
* Jab task **wait** karta hai

**Kyun kaam karta hai?**

* I/O wait ke time dusra thread run ho jata hai

**Limit**

* **GIL** → CPU-bound me speed-up nahi

---

### 2. Async / Await — **kab aur kyun**

**Async/Await kya hai?**

* **Single thread**, event-loop based concurrency
* Tasks cooperative hote hain (`await` pe control chhodte hain)

**Kab use karein?**

* **High-scale I/O** (APIs, sockets, microservices)
* Thousands of concurrent requests

**Kyun use karein?**

* Threads se **lighter**
* Kam memory, zyada scalability

**Limit**

* CPU-bound ke liye useless
* Async-compatible libraries chahiye

---

### 3. Multiprocessing (Processes) — **kab aur kyun**

**Process kya hai?**

* Har process ka **alag Python interpreter**
* **No GIL sharing**

**Kab use karein?**

* **CPU-intensive tasks**

  * Image processing
  * ML
  * Heavy computations

**Kyun best hai?**

* True **parallel execution**
* All CPU cores use hote hain

**Limit**

* Zyada memory
* IPC cost (data sharing slow)

---

##! One-glance summary (interview gold)

| Scenario                 | Use this        |
| ------------------------ | --------------- |
| I/O wait (few tasks)     | Threading       |
| I/O wait (massive scale) | Async / Await   |
| CPU-intensive            | Multiprocessing |

---

### One-line interview answer

> Threading aur async/await I/O-bound tasks ke liye use hote hain, jabki multiprocessing CPU-intensive tasks ke liye use hota hai kyunki ye GIL bypass karta hai.

---

## 17. GIL (Global Interpreter Lock)

### GIL (Global Interpreter Lock) — Hinglish, complete & exact


**GIL ek mutex (lock)** hai jo ensure karta hai ki **CPython interpreter me ek time par sirf ek thread hi Python bytecode execute kare**.

👉 Matlab: **multi-threading hote hue bhi CPU instructions parallel me nahi chalte (CPython me)**.

---

## GIL kyun exist karta hai? (WHY it is important)

### 1. **Memory management simple rakhne ke liye**

* Python me **reference counting** GC use hota hai
* Multiple threads agar same object ka refcount change karein → **race condition**
* GIL isko prevent karta hai

### 2. **Thread-safety guarantee**

* Python ke core data structures (`list`, `dict`) thread-safe ban jaate hain
* Interpreter internally locks manage nahi karta, GIL karta hai

### 3. **Performance trade-off**

* Single-thread performance fast
* Interpreter code simpler aur stable

👉 GIL = **simplicity + safety > parallelism**

---

##  GIL kahan use hota hai? (WHERE)

* **Sirf CPython implementation me**
* Jab:

  * `threading` module use hota hai
  * Multiple threads CPU-bound kaam karte hain

❌ **Does NOT affect**:

* `multiprocessing` (alag processes)
* `async/await` (single-thread event loop)
* I/O operations (GIL I/O ke time release ho jata hai)

---

## GIL ka real impact

### CPU-bound + threads

❌ No speedup

```text
2 threads + CPU task ≈ 1 core usage
```

### I/O-bound + threads

✅ Works well

* File read/write
* Network calls
  (GIL I/O ke time release ho jata hai)

---

## GIL aur Async/Await

* Async me **single thread hota hai**
* GIL irrelevant ho jata hai
* Concurrency event loop se milti hai

---

## GIL aur Multiprocessing

* Har process ka **alag GIL**
* True parallelism
* All CPU cores use hote hain

---

## One-line interview answer

> GIL CPython ka ek global lock hai jo ek time par sirf ek thread ko Python bytecode execute karne deta hai, taaki memory management aur thread-safety simple rahe; ye threading ko CPU-bound tasks me limit karta hai, isliye CPU-heavy kaam ke liye multiprocessing use hoti hai.

---

## 18. What are coroutines and how do they differ from threads?

### Coroutines vs Threads (Hinglish, concise & complete)

---

## Coroutines kya hote hain?

* Coroutines **special functions** hote hain jo execution **pause (`await`) aur resume** kar sakte hain
* `async def` aur `await` se bante hain
* **Single thread**, event-loop based concurrency

```python
async def task():
    await asyncio.sleep(1)
```

---

## Threads kya hote hain?

* Threads **OS-level execution units** hote hain
* Same process ke andar parallel execution
* `threading` module se bante hain

```python
from threading import Thread
```

---

## Key differences

| Feature        | Coroutines            | Threads               |
| -------------- | --------------------- | --------------------- |
| Execution      | Cooperative (`await`) | Preemptive (OS)       |
| Thread count   | Single thread         | Multiple threads      |
| Context switch | Cheap                 | Expensive             |
| GIL impact     | Not affected          | Affected (CPU-bound)  |
| Best for       | High-scale I/O        | I/O-bound (low scale) |
| CPU-bound      | ❌                     | ❌ (use processes)     |

---

## One-line interview answer

> Coroutines async/await ke through cooperative concurrency provide karte hain ek single thread me, jabki threads OS-managed hote hain aur GIL ki wajah se Python me CPU-bound parallelism nahi de pate.

---

## 19. what is monkey patching in python?
### Monkey Patching in Python (Hinglish, concise & exact)

**Monkey patching kya hota hai?**
Monkey patching ka matlab hai **runtime par kisi module, class, ya object ka behavior modify kar dena**, bina original source code change kiye.

---

### Example

```python
import math

def fake_sqrt(x):
    return 0

math.sqrt = fake_sqrt
```

Ab:

```python
math.sqrt(9)  # 0
```

---

### Kab use hota hai?

* Testing (mocking)
* Temporary behavior override
* Legacy code fixes

---

### Risks

* Unpredictable behavior
* Hard to debug
* Breaks encapsulation

---

### One-line interview answer

> Monkey patching Python me runtime par kisi existing module ya object ke methods ko replace karna hota hai, bina original code change kiye.

---

## 20. Class

A **class** is a blueprint or template that defines the **structure and behavior** of objects.
It groups **data (attributes)** and **functions (methods)** that operate on that data into a single unit.

---

## Object

An **object** is an **instance of a class**.
It represents a real entity created using the class blueprint and holds **actual values** for the attributes defined in the class.

---

## Encapsulation

**Encapsulation** is the concept of **bundling data and methods together** and **restricting direct access** to internal details of an object.
It helps protect data, enforce controlled access, and improve maintainability.

Definition: Bundling data (attributes) and methods that operate on that data together in a single unit (class), while hiding internal implementation details.
Simple explanation: Wrapping data and code together, and controlling access to them.
---

## Inheritance

**Inheritance** is a mechanism where one class (**child/subclass**) **acquires the properties and methods** of another class (**parent/superclass**).
It promotes **code reuse** and establishes an **is-a relationship** between classes.

---

## Polymorphism

**Polymorphism** means **one interface, multiple behaviors**.
The same method name can behave differently depending on the object that calls it, enabling flexible and extensible code.

Definition: The ability of different objects to respond to the same method call in different ways.
Simple explanation: "Many forms" - same interface, different implementations.

---

## Abstraction

**Abstraction** is the concept of **exposing only essential features** of an object while **hiding implementation details**.
It focuses on *what an object does* rather than *how it does it*.

---

## Instance Methods

**Instance methods** are methods that operate on **specific object instances**.
They take `self` as the first parameter and can access or modify **instance variables**.

---

## Class Methods

**Class methods** are methods that operate on the **class itself**, not on individual objects.
They take `cls` as the first parameter and are commonly used to work with **class-level data** or as alternative constructors.

---

## Static Methods

**Static methods** are methods that **do not depend on instance or class data**.
They are logically related to the class but behave like **normal functions**, and do not take `self` or `cls`.

---

## 21. Method Resolution Order (MRO)

**Method Resolution Order (MRO)** is the **order in which Python searches for a method or attribute in a class hierarchy**, especially in **multiple inheritance**.

Python follows the **C3 linearization algorithm** to determine this order.

---

### Why MRO is important

* Resolves **ambiguity** in multiple inheritance
* Ensures **consistent and predictable method lookup**
* Prevents the **diamond problem**
* Controls how `super()` works

---

### How Python looks up methods

Python searches:

1. The current class
2. Parent classes **left to right**
3. Following the MRO sequence
4. Ends at `object`

---

### Example

```python
class A: pass
class B(A): pass
class C(A): pass
class D(B, C): pass

print(D.mro())
```

Output:

```text
[D, B, C, A, object]
```

---

### Key interview points

* MRO is stored in `__mro__`
* `super()` follows MRO, not immediate parent
* Only relevant in **multiple inheritance**

---

### One-line interview answer

> Method Resolution Order is the order in which Python searches for methods and attributes in a class hierarchy, determined using the C3 linearization algorithm.

---

## 22. How to prevent a class from being inherited?

### Python me kisi class ko inherit hone se kaise rokte hain? (Interview-ready)

**Direct answer:**
Python me **inheritance ko 100% language-level par block nahi kar sakte**, but **practically prevent** kar sakte ho.

---

## `__init_subclass__` use karke (MOST COMMON, PYTHONIC)

```python
class FinalClass:
    def __init_subclass__(cls, **kwargs):
        raise TypeError("This class cannot be inherited")
```

Ab:

```python
class Child(FinalClass):
    pass
```

➡️ **TypeError aayega**

**Why:**
`__init_subclass__` automatically call hota hai jab koi subclass banane ki koshish karta hai.

---

## One-line interview answer

> Python me inheritance ko strictly block nahi kiya ja sakta, lekin `__init_subclass__` ka use karke practically prevent kiya ja sakta hai.

---

## 1. Pehle clear karo: `__init__` vs `__init_subclass__`

### `__init__`

* **Kab call hota hai?**
  👉 Jab **object create hota hai**

```python
obj = MyClass()   # __init__ call hota hai
```

* Iska kaam: **object initialize karna**

---

### `__init_subclass__`

* **Kab call hota hai?**
  👉 Jab **koi nayi subclass define hoti hai**, object banne se **pehle**

```python
class Child(Parent):   # yahin __init_subclass__ call hota hai
    pass
```

* Iska kaam: **subclass creation ko control karna**

⚠️ Ye **object creation se related nahi hai**.

---

## 2. Ab main confusion clear karte hain

> “`__init__` bhi automatically call hota hai, to wahi kyun use nahi kiya?”

### Reason:

❌ `__init__` **bahut late call hota hai**
✔️ Inheritance ko **object banne se pehle hi block karna hota hai**

Inheritance hoti hai **class banate time**, object banate time nahi.

---

## 3. Inheritance ka timeline (IMPORTANT)

```python
class Child(Parent):
    pass
```

Yahan sequence:

1. Python `Child` class banata hai
2. Parent ka `__init_subclass__` call hota hai  ✅
3. **Agar error raise ho gaya → class banegi hi nahi**
4. Object creation tak baat hi nahi pahunchti

👉 Isliye `__init__` useless hai is case me.

---

## 4. Ab main question ka MAIN point 👇

> “Error hi aagaya, to use kya hua?”

### Answer:

**Error aana hi PURPOSE hai.**

Hum chahte hi ye hain ki:

* ❌ Koi bhi is class ko inherit na kar sake
* ❌ Class creation stage pe hi fail ho jaye

```python
class FinalClass:
    def __init_subclass__(cls, **kwargs):
        raise TypeError("This class cannot be inherited")
```

👉 Matlab:

* Jaise hi koi inherit kare
* Turant error
* Class exist hi nahi karegi

✔️ Ye exactly wahi hai jo Java ke `final` class karta hai.

---

## 5. Short interview explanation (yaad rakhne layak)

> `__init__` object creation ke time call hota hai, jabki `__init_subclass__` class creation ke time call hota hai. Inheritance ko object banne se pehle hi block karna hota hai, isliye inheritance prevent karne ke liye `__init_subclass__` use kiya jata hai.

---

## 7. Bottom line (one sentence)

**`__init_subclass__` ka use hi ye hai ki inheritance ko class-definition stage pe hi fail kar diya jaaye.**

Agar ab bhi ek line unclear ho, ussi line ka doubt poochho.

---

13. How do you use os and sys modules for interacting with operating system?

### Using `os` and `sys` modules to interact with the Operating System (Interview-ready)

---

## `os` module

Used for **OS-level operations** like files, directories, processes, and environment variables.

### Common uses

* File & directory operations

  ```python
  os.getcwd()
  os.listdir()
  os.mkdir("test")
  os.remove("a.txt")
  ```
* Path handling

  ```python
  os.path.exists("a.txt")
  os.path.join("a", "b")
  ```
* Environment variables

  ```python
  os.environ["HOME"]
  ```
* Run system commands / processes

  ```python
  os.system("ls")
  ```

---

## `sys` module

Used for **interacting with the Python runtime and interpreter**.

### Common uses

* Command-line arguments

  ```python
  sys.argv
  ```
* Program exit

  ```python
  sys.exit(1)
  ```
* Module search path

  ```python
  sys.path
  ```
* Standard I/O streams

  ```python
  sys.stdin
  sys.stdout
  sys.stderr
  ```

---

## Key difference (important)

* `os` → **Operating system interactions**
* `sys` → **Python interpreter interactions**

---

## One-line interview answer

> The `os` module is used for interacting with the operating system such as files, directories, and environment variables, while the `sys` module is used to interact with the Python interpreter, including command-line arguments, exit handling, and module paths.

---

14. Fast API VS Django

### FastAPI and Django — interview-ready explanation
---

## FastAPI

**FastAPI** is a **modern, high-performance Python web framework** used to build **REST APIs and backend services**.

**Key points you should say:**

* Designed mainly for **API development**
* Very **fast** (built on Starlette + Pydantic)
* Automatic **request validation** and **OpenAPI/Swagger docs**
* Uses **type hints** for data validation
* Best suited for **microservices**, **async APIs**, and **high-performance backends**

**Used for:**

* REST APIs
* Microservices
* Backend for frontend (BFF)
* High-concurrency systems

---

## Django

**Django** is a **full-stack Python web framework** used to build **complete web applications** quickly.

**Key points you should say:**

* Comes with **batteries included**
* Built-in **ORM, authentication, admin panel**
* Strong focus on **security** and **scalability**
* More opinionated structure

**Used for:**

* Full web applications
* Data-driven websites
* Admin dashboards
* Monolithic backend systems

---

## Core difference (must say in interview)

| Aspect            | FastAPI   | Django                  |
| ----------------- | --------- | ----------------------- |
| Purpose           | API-first | Full web framework      |
| Performance       | Very high | Moderate                |
| Async support     | Native    | Limited                 |
| Built-in features | Minimal   | Many (ORM, auth, admin) |

---

## One-line interview answer

> FastAPI is a lightweight, high-performance framework mainly used for building APIs and microservices, while Django is a full-stack framework used to build complete web applications with built-in features like ORM, authentication, and admin panels.

---

### When to use FastAPI vs Django (Interview-ready)

---

## FastAPI is preferred for

**Applications where performance and APIs are the priority.**

**Use FastAPI when:**

* Building **REST APIs / microservices**
* Need **high concurrency** and **low latency**
* Async I/O heavy systems (APIs, real-time services)
* Backend for **mobile apps / SPAs**
* Lightweight, scalable services

**Why:**

* Native **async/await** support
* Very fast request handling
* Automatic validation + API docs
* Minimal overhead

---

## Django is preferred for

**Applications that need a complete web platform.**

**Use Django when:**

* Building **full-fledged web applications**
* Need **ORM, auth, admin, sessions** out of the box
* Data-heavy, business-driven apps
* Rapid development with standard patterns
* Monolithic backend systems

**Why:**

* “Batteries-included” framework
* Mature ecosystem
* Strong security defaults
* Excellent for CRUD-heavy apps

---

## Short decision rule (say this confidently)

> Use FastAPI for high-performance, API-centric and microservice-based applications, and use Django for full-stack, data-driven web applications where built-in features and rapid development matter.

---

15. What is purpose of request module in Python?
### Purpose of `requests` module in Python (Interview-ready)

**`requests`** is a **third-party Python library** used to **send HTTP requests and interact with web services and APIs**.

---

### What it does

* Sends HTTP requests: **GET, POST, PUT, DELETE**
* Handles **headers, query params, JSON, form data**
* Manages **authentication, cookies, sessions**
* Parses **responses** (status codes, headers, body)

---

### Example

```python
import requests

r = requests.get("https://api.example.com/users")
print(r.status_code)
print(r.json())
```

---

### Why it is used

* Simple and readable API
* Hides low-level networking complexity
* More convenient than `urllib`

---

### One-line interview answer

> The `requests` module is used to make HTTP requests in Python, allowing applications to communicate with APIs and web services in a simple and user-friendly way.

---

## 16. How would you automate repetitive tasks in Python? (Interview-ready, exact)

I automate repetitive tasks in Python by **identifying the repeatable steps**, converting them into **scripts or functions**, and scheduling or triggering them automatically.

---

## Common automation approaches

### 1. File system automation

* Use `os`, `pathlib`, `shutil`
* Tasks: rename files, move files, cleanup logs, backups

```python
import shutil
shutil.move("a.txt", "backup/a.txt")
```

---

### 2. Process & system automation

* Use `subprocess`
* Tasks: run shell commands, deploy scripts, system checks

```python
import subprocess
subprocess.run(["ls", "-l"])
```

---

### 3. Data automation

* Use `csv`, `json`, `pandas`
* Tasks: report generation, data cleanup, ETL

---

### 4. Web & API automation

* Use `requests`, `httpx`
* Tasks: call APIs, sync data, monitoring

---

### 5. Task scheduling

* Use **cron** (Linux) / Task Scheduler (Windows)
* Or Python schedulers (`schedule`, `APScheduler`)

---

### 6. Error handling & logging

* Add retries, logging (`logging` module)
* Make scripts idempotent

---

## Key professional practices (important)

* Config via env variables / config files
* Modular scripts, not monoliths
* Proper logging and exit codes
* Run scripts non-interactively

---

### One-line interview answer

> I automate repetitive tasks in Python by scripting file, system, data, or API operations using standard libraries, and then scheduling them with cron or a task scheduler with proper logging and error handling.

---

## 17. How do you automate web browsing using Python.

### How do you automate web browsing using Python? (Interview-ready, exact)

I automate web browsing in Python by using **browser automation tools** that can control a real browser programmatically.

---

## Main tools used

### 1. **Selenium**

* Automates **real browsers** (Chrome, Firefox)
* Can click buttons, fill forms, scroll, download files
* Used when **JavaScript rendering** is required

```python
from selenium import webdriver
driver = webdriver.Chrome()
driver.get("https://example.com")
```

---

### 2. **Playwright** (modern alternative)

* Faster and more reliable than Selenium
* Supports **headless browsing**
* Good for modern, JS-heavy websites

---

### 3. **Requests + BeautifulSoup** (NOT real browsing)

* Used only for **static pages**
* No JavaScript execution
* Faster and lightweight

---

## When to use what (important)

| Scenario               | Tool                      |
| ---------------------- | ------------------------- |
| JS-heavy sites         | Selenium / Playwright     |
| Form submission, login | Selenium / Playwright     |
| Static pages           | Requests + BeautifulSoup  |
| Scraping at scale      | Headless browser + queues |

---

## Professional considerations

* Handle waits (implicit/explicit waits)
* Run in headless mode
* Respect robots.txt & rate limits
* Avoid detection where applicable

---

### One-line interview answer

> Web browsing automation in Python is done using tools like Selenium or Playwright to control real browsers for JavaScript-heavy sites, while Requests and BeautifulSoup are used for lightweight automation on static pages.

---

## 18. How can python scripts be used for system administration.

### How can Python scripts be used for system administration? (Interview-ready, exact)

Python scripts are used in system administration to **automate, monitor, and manage operating system tasks**, reducing manual effort and human error.

---

## Key uses in system administration

### 1. User and permission management

* Automate user creation, deletion, permission checks
* Interface with system commands

```python
import subprocess
```

---

### 2. File and disk management

* Cleanup logs
* Backup and archive files
* Monitor disk usage

```python
import shutil, os
```

---

### 3. Process and service monitoring

* Check running processes
* Restart failed services
* Monitor CPU, memory

```python
import psutil
```

---

### 4. Network administration

* Ping hosts
* Check ports
* Monitor connectivity

```python
import socket
```

---

### 5. Task scheduling

* Run scripts via **cron** or **systemd timers**
* Automate routine maintenance

---

## Professional practices

* Logging and alerts
* Idempotent scripts
* Config via environment variables
* Non-interactive execution

---

### One-line interview answer

> Python scripts are widely used in system administration to automate tasks such as user management, file operations, system monitoring, and scheduled maintenance, improving reliability and efficiency.
