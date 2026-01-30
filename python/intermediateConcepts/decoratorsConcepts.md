## **Decorators Kya Hain?**

**Definition:** Decorator ek aisa function hai jo **dusre function ko modify** karta hai **bina uske code ko change kiye**. Ye function ke behavior ko extend ya enhance karta hai.

**Simple Words Mein:** Decorator ek wrapper hai jo kisi function ke upar ek extra layer add kar deta hai.

**Symbol:** `@` (at the rate) symbol use hota hai decorators ke liye.

**Kyu Use Karte Hain?**
- Function mein extra functionality add karni ho bina original code change kiye
- Code reusability - ek baar likho, kahin bhi use karo
- Logging, timing, authentication, validation jaise common tasks ke liye
- Code ko clean aur readable banane ke liye

---

## **Basic Concept - Functions as Objects**

Python mein **functions bhi objects hain**. Iska matlab:
- Functions ko variables mein store kar sakte ho
- Functions ko arguments mein pass kar sakte ho
- Functions ko return kar sakte ho

```python
def greet():
    return "Hello!"

# Function ko variable mein store kiya
say_hello = greet
print(say_hello())  # Output: Hello!
```

---

## **Step 1: Function ko Function Mein Pass Karna**

```python
def shout(func):
    # func ko call karke uska result uppercase mein return kar rahe
    return func().upper()

def greet():
    return "hello"

print(shout(greet))  # Output: HELLO
```

**Samjhe kya hua?**
- `greet` function ko `shout` function mein pass kiya
- `shout` ne `greet()` call kiya aur result ko uppercase mein convert kar diya

---

## **Step 2: Function ke Andar Function (Nested Function)**

```python
def outer_function():
    print("Outer function chalaa")
    
    def inner_function():
        print("Inner function chalaa")
    
    inner_function()  # Inner ko call kiya

outer_function()
# Output:
# Outer function chalaa
# Inner function chalaa
```

---

## **Step 3: Function ko Return Karna**

```python
def outer():
    def inner():
        return "Inner function"
    
    return inner  # Function ko return kar rahe (call nahi kar rahe)

# outer() ek function return karega
my_func = outer()
print(my_func())  # Ab my_func actually inner function hai
# Output: Inner function
```

---

## **Ab Actual Decorator Banate Hain**

### **Simple Decorator Example**

```python
def my_decorator(func):
    def wrapper():
        print("Function se pehle kuch kaam")
        func()  # Original function ko call kiya
        print("Function ke baad kuch kaam")
    
    return wrapper

def say_hello():
    print("Hello!")

# Decorator manually apply kiya
say_hello = my_decorator(say_hello)
say_hello()

# Output:
# Function se pehle kuch kaam
# Hello!
# Function ke baad kuch kaam
```

**Kya hua yaha?**
1. `my_decorator` ne `say_hello` function ko wrap kar liya
2. Ab jab `say_hello()` call hoga, to actually `wrapper()` call hoga
3. `wrapper()` extra kaam karega + original function ko bhi call karega

---

## **@ Symbol Use Karke (Pythonic Way)**

Upar wale code ko clean tarike se likhte hain:

```python
def my_decorator(func):
    def wrapper():
        print("Function se pehle kuch kaam")
        func()
        print("Function ke baad kuch kaam")
    return wrapper

# @ symbol se decorator apply kiya
@my_decorator
def say_hello():
    print("Hello!")

say_hello()

# Output:
# Function se pehle kuch kaam
# Hello!
# Function ke baad kuch kaam
```

**Ye dono same hain:**
```python
# Method 1
say_hello = my_decorator(say_hello)

# Method 2 (clean aur readable)
@my_decorator
def say_hello():
    print("Hello!")
```

---

## **Arguments Wale Functions Ke Liye Decorator**

Agar function mein arguments hain, to decorator mein `*args` aur `**kwargs` use karte hain:

```python
def my_decorator(func):
    def wrapper(*args, **kwargs):  # Koi bhi arguments accept karega
        print("Function call hone wala hai")
        result = func(*args, **kwargs)  # Arguments pass kiye
        print("Function call ho gaya")
        return result
    return wrapper

@my_decorator
def add(a, b):
    return a + b

@my_decorator
def greet(name):
    return f"Hello {name}!"

print(add(4,3))
# Output:
# Function call hone wala hai
# Function call ho gaya
# 8

print(greet("Karan"))
# Output:
# Function call hone wala hai
# Function call ho gaya
# Hello Karan!
```

---

## **Real-World Examples**

### **1. Timing Decorator - Function Kitni Der Chala**

```python
import time

def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} ne {end_time - start_time:.4f} seconds liye")
        return result
    return wrapper

@timer_decorator
def slow_function():
    time.sleep(2)
    return "Done!"

@timer_decorator
def fast_function():
    return sum(range(1000))

slow_function()
# Output: slow_function ne 2.0021 seconds liye

fast_function()
# Output: fast_function ne 0.0001 seconds liye
```

---

### **2. Logging Decorator - Track Karo Function Calls**

```python
def logger_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args: {args}, kwargs: {kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned: {result}")
        return result
    return wrapper

@logger_decorator
def multiply(a, b):
    return a * b

@logger_decorator
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

multiply(5, 3)
# Output:
# Calling multiply with args: (5, 3), kwargs: {}
# multiply returned: 15

greet("Karan", greeting="Namaste")
# Output:
# Calling greet with args: ('Karan',), kwargs: {'greeting': 'Namaste'}
# greet returned: Namaste, Karan!
```

---

### **3. Authentication Decorator - Check User Login**

```python
# def require_login(func):
#     def wrapper(user, *args, **kwargs):
#         if user.get("logged_in"):
#             return func(user, *args, **kwargs)
#         else:
#             return "Error: Please login first!"
#     return wrapper

# @require_login
# def view_profile(user):
#     return f"Welcome {user['name']}! This is your profile."

# @require_login
# def delete_account(user):
#     return f"{user['name']}, your account has been deleted."

# # Logged in user
# user1 = {"name": "Karan", "logged_in": True}
# print(view_profile(user1))
# # Output: Welcome Karan! This is your profile.

# # Not logged in user
# user2 = {"name": "Rohan", "logged_in": False}
# print(view_profile(user2))
# # Output: Error: Please login first!









```

---

### **4. Validation Decorator - Input Check Karo**

```python
def validate_positive(func):
    def wrapper(number):
        if number < 0:
            return "Error: Number must be positive!"
        return func(number)
    return wrapper

@validate_positive
def calculate_square_root(number):
    return number ** 0.5

print(calculate_square_root(16))   # Output: 4.0
print(calculate_square_root(-5))   # Output: Error: Number must be positive!
```

---

## **Multiple Decorators - Ek Saath Multiple Use Karna**

```python
def uppercase_decorator(func):
    def wrapper():
        result = func()
        return result.upper()
    return wrapper

def exclamation_decorator(func):
    def wrapper():
        result = func()
        return result + "!!!"
    return wrapper

@exclamation_decorator
@uppercase_decorator
def greet():
    return "hello"

print(greet())
# Output: HELLO!!!
```

**Order matter karta hai:**
- Pehle `uppercase_decorator` apply hoga (hello - HELLO)
- Phir `exclamation_decorator` apply hoga (HELLO - HELLO!!!)

---

## **Decorators with Parameters**

Agar decorator ko bhi arguments dene hain:

```python
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(times=3)
def say_hello():
    print("Hello!")

say_hello()
# Output:
# Hello!
# Hello!
# Hello!

@repeat(times=5)
def print_number(num):
    print(num)

print_number(7)
# Output:
# 7
# 7
# 7
# 7
# 7
```

---

## **Built-in Decorators (Python Mein Pehle Se Hain)**

### **1. `@staticmethod`**
Class method ko static banata hai (no self, no cls needed).

```python
class Math:
    @staticmethod
    def add(a, b):
        return a + b

print(Math.add(5, 3))  # Output: 8
```

### **2. `@classmethod`**
Method ko class method banata hai (cls parameter milta hai).

```python
class Employee:
    company = "EagleView"
    
    @classmethod
    def get_company(cls):
        return cls.company

print(Employee.get_company())  # Output: EagleView
```

### **3. `@property`**
Method ko attribute ki tarah use kar sakte ho.

```python
class Circle:
    def __init__(self, radius):
        self.radius = radius
    
    @property
    def area(self):
        return 3.14 * self.radius ** 2

c = Circle(5)
print(c.area)  # Method ko attribute ki tarah call kiya (no parentheses)
# Output: 78.5
```

---

## **Practical Use Cases**

| Use Case | Example |
|----------|---------|
| **Timing** | Function execution time measure karna |
| **Logging** | Function calls track karna |
| **Authentication** | User login check karna |
| **Caching** | Results cache karna for faster access |
| **Validation** | Input data validate karna |
| **Rate Limiting** | API calls limit karna |
| **Debugging** | Function behavior debug karna |

---

## **Decorator vs Normal Function**

### **Without Decorator (Repetitive Code)**
```python
def func1():
    print("Starting...")
    print("Func1 working")
    print("Ending...")

def func2():
    print("Starting...")
    print("Func2 working")
    print("Ending...")
```

### **With Decorator (Clean Code)**
```python
def start_end_decorator(func):
    def wrapper():
        print("Starting...")
        func()
        print("Ending...")
    return wrapper

@start_end_decorator
def func1():
    print("Func1 working")

@start_end_decorator
def func2():
    print("Func2 working")
```

---

## **Yaad Rakhne Wali Baatein**

**Decorator = Function ko wrap karne wala function**  
**`@` symbol se apply hota hai**  
**Extra functionality add karta hai bina original code change kiye**  
**`*args, **kwargs` se koi bhi arguments handle kar sakte ho**  
**Multiple decorators ek saath use kar sakte ho**  
**Built-in decorators: `@staticmethod`, `@classmethod`, `@property`**  

---

## **Summary**

```python
# Decorator banaya
def my_decorator(func):
    def wrapper(*args, **kwargs):
        # Before function execution
        result = func(*args, **kwargs)
        # After function execution
        return result
    return wrapper

# Decorator apply kiya
@my_decorator
def my_function():
    pass
```

Samajh aaya? Decorator basically ek **reusable wrapper** hai jo function ke behavior ko enhance karta hai! 


-----------

2. DECORATORS
What are Decorators?
Functions that modify the behavior of other functions/methods without changing their code.
Basic Function Decorator
pythondef timer_decorator(func):
    import time
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer_decorator
def slow_function():
    import time
    time.sleep(2)
    return "Done"

# Equivalent to: slow_function = timer_decorator(slow_function)
slow_function()  # slow_function took 2.0001 seconds
Decorator with Arguments
pythondef repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(times=3)
def greet(name):
    print(f"Hello, {name}!")

greet("Karan")
# Output:
# Hello, Karan!
# Hello, Karan!
# Hello, Karan!
Practical Decorators for DevOps/Platform Engineering
Logging Decorator
pythondef log_execution(func):
    import logging
    def wrapper(*args, **kwargs):
        logging.info(f"Executing {func.__name__} with args={args}, kwargs={kwargs}")
        try:
            result = func(*args, **kwargs)
            logging.info(f"{func.__name__} completed successfully")
            return result
        except Exception as e:
            logging.error(f"{func.__name__} failed: {str(e)}")
            raise
    return wrapper

@log_execution
def deploy_application(app_name, environment):
    print(f"Deploying {app_name} to {environment}")
Retry Decorator
pythonimport time

def retry(max_attempts=3, delay=1):
    def decorator(func):
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts == max_attempts:
                        raise
                    print(f"Attempt {attempts} failed. Retrying in {delay}s...")
                    time.sleep(delay)
        return wrapper
    return decorator

@retry(max_attempts=3, delay=2)
def fetch_from_api(url):
    import requests
    response = requests.get(url)
    response.raise_for_status()
    return response.json()
Authentication Decorator
pythondef require_auth(func):
    def wrapper(*args, **kwargs):
        # Simulating token check
        token = kwargs.get('token')
        if not token or token != "valid_token":
            raise PermissionError("Authentication required")
        return func(*args, **kwargs)
    return wrapper

@require_auth
def delete_resource(resource_id, token=None):
    print(f"Deleting resource {resource_id}")

delete_resource("res123", token="valid_token")  # Works
# delete_resource("res123")  # Raises PermissionError
Class Method Decorators
pythonclass APIClient:
    def __init__(self):
        self.base_url = "https://api.example.com"
    
    @staticmethod
    def validate_response(func):
        def wrapper(*args, **kwargs):
            response = func(*args, **kwargs)
            if response.status_code != 200:
                raise Exception(f"API error: {response.status_code}")
            return response.json()
        return wrapper
    
    @validate_response
    def get_data(self, endpoint):
        import requests
        return requests.get(f"{self.base_url}/{endpoint}")
functools.wraps (Important!)
pythonfrom functools import wraps

def my_decorator(func):
    @wraps(func)  # Preserves original function metadata
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@my_decorator
def example():
    """This is an example function"""
    pass

print(example.__name__)  # 'example' (without @wraps, would be 'wrapper')
print(example.__doc__)   # 'This is an example function'
