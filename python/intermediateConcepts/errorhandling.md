Perfect! Chalo **Error Handling** se start karte hain - **interview focused** way mein.

---

# **5. ERROR HANDLING**

## **Concept - Error Handling kya hai?**

**Simple words mein:**
- Jab code run hota hai to **errors/exceptions** aa sakte hain (file not found, network fail, wrong input, etc.)
- Error handling ka matlab hai - **errors ko gracefully handle karna** taaki program crash na ho
- Python mein `try-except` blocks use karte hain errors ko catch karne ke liye

**Kyu zaruri hai?**
- Production mein code crash nahi hona chahiye
- User ko proper error message dikhana chahiye
- Logging ke liye - debugging easy ho
- **DevOps/Platform Engineering mein critical** - scripts fail ho to system down ho sakta hai

---

## **Basic Syntax**

```python
try:
    # Risky code jo error de sakta hai
    result = 10 / 0
except ZeroDivisionError:
    # Error handle karo
    print("Cannot divide by zero!")
except Exception as e:
    # Koi bhi aur error
    print(f"Error occurred: {e}")
else:
    # Agar koi error NAHI aaya (optional)
    print("Success!")
finally:
    # Yeh ALWAYS chalega (cleanup ke liye)
    print("Cleanup done")
```

**Output:**
```
Cannot divide by zero!
Cleanup done
```

---

## **Important Exception Types (Interview ke liye yaad rakho)**

```python
# 1. ValueError - Wrong value type
try:
    age = int("abc")  # String to int conversion fail
except ValueError:
    print("Invalid value")

# 2. KeyError - Dictionary mein key nahi mili
try:
    data = {"name": "Karan"}
    print(data["age"])  # age key nahi hai
except KeyError:
    print("Key not found")

# 3. FileNotFoundError - File exist nahi karti
try:
    file = open("missing.txt", "r")
except FileNotFoundError:
    print("File doesn't exist")

# 4. IndexError - List index out of range
try:
    nums = [1, 2, 3]
    print(nums[10])
except IndexError:
    print("Index out of range")

# 5. TypeError - Wrong data type operation
try:
    result = "hello" + 5  # String + int nahi ho sakta
except TypeError:
    print("Type mismatch")
```

---

## **Custom Exceptions (Apne khud ke exceptions)**

**Kab use karte hain?**
- Jab Python ke built-in exceptions enough nahi hain
- Apni specific errors define karni ho (DeploymentError, ValidationError, etc.)

```python
# Custom exception class banao
class DeploymentError(Exception):
    """Jab deployment fail ho"""
    pass

class ValidationError(Exception):
    """Jab input validation fail ho"""
    def __init__(self, field, message):
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")

# Use karo
def deploy_to_aws(environment):
    if environment not in ["dev", "staging", "prod"]:
        raise ValidationError("environment", "Invalid environment")
    
    # Simulate deployment failure
    if environment == "prod":
        raise DeploymentError("Production deployment failed!")
    
    print(f"Deployed to {environment}")

# Handle karo
try:
    deploy_to_aws("prod")
except ValidationError as e:
    print(f"Validation failed: {e}")
except DeploymentError as e:
    print(f"Deployment error: {e}")
```

---

## **Platform Engineering ke liye Real Examples**

### **Example 1: API Call with Error Handling**
```python
import requests

def fetch_ec2_instances(region):
    """AWS EC2 instances fetch karo with proper error handling"""
    try:
        response = requests.get(
            f"https://api.aws.com/ec2/{region}",
            timeout=5  # 5 second timeout
        )
        response.raise_for_status()  # 4xx, 5xx errors ko exception banao
        return response.json()
    
    except requests.Timeout:
        print("Request timeout - AWS API slow hai")
        return None
    
    except requests.HTTPError as e:
        if e.response.status_code == 404:
            print("Invalid region")
        elif e.response.status_code == 500:
            print("AWS server error")
        return None
    
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None
    
    finally:
        print("API call completed")
```

**Yahan kya seekha:**
- Specific exceptions catch karo (Timeout, HTTPError)
- Generic Exception last mein rakho
- `finally` mein cleanup/logging karo

---

### **Example 2: File Operations (Config Files)**
```python
import json

def load_config(config_file):
    """Configuration file load karo safely"""
    try:
        with open(config_file, 'r') as f:
            config = json.load(f)
        return config
    
    except FileNotFoundError:
        print(f"{config_file} not found. Using default config.")
        return {"env": "dev", "port": 8000}  # Default config
    
    except json.JSONDecodeError:
        print("Invalid JSON format in config file")
        raise  # Error ko re-raise karo (caller ko handle karne do)
    
    except PermissionError:
        print("No permission to read config file")
        raise  # Critical error - caller ko batao

# Usage
config = load_config("app_config.json")
print(config)
```

**Key points:**
- `FileNotFoundError` - Gracefully handle with defaults
- `JSONDecodeError` - Re-raise (critical error hai)
- `raise` use karke error ko caller tak bhejo

---

### **Example 3: Retry Logic (DevOps mein common)**
```python
import time

def retry_operation(func, max_retries=3, delay=2):
    """Koi operation ko retry karo agar fail ho"""
    for attempt in range(1, max_retries + 1):
        try:
            result = func()
            print(f"Success on attempt {attempt}")
            return result
        
        except Exception as e:
            print(f"Attempt {attempt} failed: {e}")
            
            if attempt == max_retries:
                print("Max retries reached. Giving up.")
                raise  # Last attempt fail - error throw karo
            
            print(f"Retrying in {delay} seconds...")
            time.sleep(delay)

# Example function jo fail ho sakta hai
def unstable_api_call():
    import random
    if random.random() < 0.7:  # 70% chance of failure
        raise ConnectionError("API unreachable")
    return {"status": "success"}

# Use retry logic
try:
    result = retry_operation(unstable_api_call, max_retries=3, delay=1)
    print(result)
except Exception as e:
    print(f"Operation failed permanently: {e}")
```

**Output example:**
```
Attempt 1 failed: API unreachable
Retrying in 1 seconds...
Attempt 2 failed: API unreachable
Retrying in 1 seconds...
Success on attempt 3
{'status': 'success'}
```

---

## **Best Practices (Interview mein impress karne ke liye)**

### **1. Specific Exceptions First, Generic Last**
```python
# ❌ WRONG
try:
    result = int(user_input)
except Exception:  # Too broad - sab kuch catch kar lega
    print("Error")

# ✅ CORRECT
try:
    result = int(user_input)
except ValueError:  # Specific error
    print("Invalid number")
except Exception as e:  # Fallback
    print(f"Unexpected error: {e}")
```

### **2. Don't Use Bare `except`**
```python
# ❌ WRONG - KeyboardInterrupt bhi catch ho jayega
try:
    risky_code()
except:
    pass

# ✅ CORRECT
try:
    risky_code()
except Exception as e:
    print(f"Error: {e}")
```

### **3. Logging with Exceptions**
```python
import logging

logging.basicConfig(level=logging.INFO)

try:
    deploy_application()
except Exception as e:
    # exc_info=True -> Full stack trace log hoga
    logging.error(f"Deployment failed: {e}", exc_info=True)
    raise
```

### **4. Use `else` and `finally` Properly**
```python
try:
    data = fetch_data()
except Exception as e:
    print(f"Fetch failed: {e}")
else:
    # Only runs if NO exception
    print("Data fetched successfully")
    process_data(data)
finally:
    # ALWAYS runs (cleanup)
    close_connection()
```

---

## **Interview Questions (100% puchh sakte hain)**

### **Q1: `raise` vs `raise Exception` vs `raise from` mein kya difference hai?**

```python
# 1. raise - Current exception ko re-raise karo
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Logging error...")
    raise  # Same exception ko caller tak bhejo

# 2. raise Exception - Naya exception raise karo
try:
    result = 10 / 0
except ZeroDivisionError:
    raise ValueError("Custom error message")

# 3. raise from - Exception chaining (ek error ke cause ko show karo)
try:
    result = 10 / 0
except ZeroDivisionError as e:
    raise ValueError("Cannot calculate") from e
    # Output mein dono exceptions show honge
```

**Answer:** 
- `raise` - Existing exception ko dobara throw karo
- `raise Exception()` - Naya exception create karo
- `raise from` - Exception chaining (cause track karo)

---

### **Q2: `try-except` vs `if-else` - Kab kya use kare?**

```python
# ❌ Exception handling for flow control (BAD)
try:
    user_age = int(input("Age: "))
except ValueError:
    user_age = 0

# ✅ Use if-else for validation (GOOD)
user_input = input("Age: ")
if user_input.isdigit():
    user_age = int(user_input)
else:
    user_age = 0

# ✅ Use try-except for unexpected errors (GOOD)
try:
    with open("config.json") as f:
        config = json.load(f)
except FileNotFoundError:
    config = {}
```

**Answer:**
- **if-else** - Predictable conditions ke liye (validation)
- **try-except** - Unexpected errors ke liye (file not found, network fail)

---

### **Q3: Multiple exceptions ko ek saath kaise catch kare?**

```python
# Method 1: Tuple mein multiple exceptions
try:
    risky_operation()
except (ValueError, TypeError, KeyError) as e:
    print(f"Error: {e}")

# Method 2: Alag alag handle karo
try:
    risky_operation()
except ValueError:
    print("Value error")
except TypeError:
    print("Type error")
except KeyError:
    print("Key error")
```

---

### **Q4: `finally` block kab execute hota hai?**

```python
def test_finally():
    try:
        return "try block"
    except Exception:
        return "except block"
    finally:
        print("Finally always runs!")  # Yeh chalega even if return ho gaya

result = test_finally()
# Output:
# Finally always runs!
# result = "try block"
```

**Answer:** `finally` **ALWAYS** execute hota hai - chahe exception aaye, na aaye, ya return statement ho.

---

## **Quick Summary - Yaad Rakhne Ke Liye**

| Concept | Use Case |
|---------|----------|
| `try-except` | Errors ko catch karo |
| `else` | Jab error NAHI aaye |
| `finally` | Cleanup (always runs) |
| `raise` | Exception throw karo |
| Custom Exceptions | Apni specific errors |
| Specific > Generic | ValueError pehle, Exception baad mein |
| Logging | `logging.error(..., exc_info=True)` |

---

**Iske baad kya padhe?**
Ab tum batao - next topic kaunsa cover kare? Decorators? Generators? Context Managers? Ya koi aur Python topic?