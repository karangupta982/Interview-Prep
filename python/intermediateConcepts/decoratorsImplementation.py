
def timer(func):
    import time
    def wrapper(*args, **kwargs):
        start_time = time.time()
        func()
        end_time = time.time()
        print(f"{func.__name__} function took {end_time - start_time:.4f}")

    return wrapper


@timer
def slow_function():
    import time
    time.sleep(3)
    print("Hi after 3 second")

@timer
def fast_function():
    ans = 0
    for _ in range(100000):
        ans += 1
    print(f"ans is {ans}")


# slow_function()

# fast_function()

# --------------

# Decorator with Arguments

def repeat(times):
    def decorator(func):
        def wrapper(*args,**kwargs):
            for _ in range(times):
                res = func(*args, **kwargs)
            return res
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"hello! {name}")

# greet("karan")


# -----------

# logging decorator

def log_execution(func):
    import logging
    logging.basicConfig(level=logging.INFO)
    def wrapper(*args, **kwargs):
        logging.info(f"{func.__name__} starting to execute with args={args}, kwargs={kwargs}")

        try:
            result = func(*args,**kwargs)
            logging.info(f"{func.__name__} completed successfully")
            return result
        
        except Exception as e:
            logging.error(f"{func.__name__} failed:{str(e)}")
            raise
            # After logging, execution must stop and propagate the error.

            # raise sends the original exception + original traceback upward.
            # raise → preserves original traceback
            # raise e → resets traceback (loses root cause)
    return wrapper


@log_execution
def deploy_application(app_name, environment):
    print(f"Deploying {app_name} to {environment}")


# deploy_application("digital answersheet evaluation system", "Local")


# ------------

# Retry Decorator

import time

def retry(max_attempts = 3, delays = 1):
    def decorator(func):
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts == max_attempts:
                        print("All attempts failed")
                        raise 
                    print(f"attempt {attempts} failed, Retrying in {delays}s")
                    time.sleep(delays)
        return wrapper
    return decorator

@retry(3,2)
def fetch_from_api(url):
    import requests
    response = requests.get(url)
    response.raise_for_status()
    print(response.json())


# decorator me third attempt ke fail hone ke baad apiCaller ke exception block me request aayegi
def apiCaller(url):
    try:
        fetch_from_api(url)
    except Exception as e:
        print("API completely failed")


# apiCaller("www.google.com")


# ---------------

# Authentication decorator

def require_auth(func):
    def wrapper(*args,**kwargs):
        token = kwargs.get('token')
        print("token",token)
        if not token or token != "valid_token":
            raise PermissionError("Authentication required")
        
        return func(*args, **kwargs)
    return wrapper


@require_auth
def deleting_resource(resource_id, token=None):
    print(f"Deleting resource with resource_id {resource_id}")


# deleting_resource("res1",token="valid_token")

# --------------

# Class Method decorator

# and functools.wraps are remaining so get it from 

    

                    