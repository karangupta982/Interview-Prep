

class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        print(f"opening {self.filename}")
        self.file = open(self.filename, self.mode)
        return self.file
    
    def __exit__(self,exc_type,exc_value, exc_traceback):
        if self.file:
            self.file.close()
        
        print(f"{self.filename} has been closed")
        return False
    
# with FileManager('python/intermediateConcepts/test.txt','r') as f:
#     lines = f.readlines()
    # print(lines)


# __exit__() ka return value Python ko batata hai:
# “Exception ko handle ho chuki maanun ya aage fail hone doon?”

# Python internally kya karta hai (REAL FLOW)

# with statement ka actual logic simplified:

# cm = FileManager(...)
# cm.__enter__()
# try:
#     # with block
# except Exception as e:
#     handled = cm.__exit__(type(e), e, e.__traceback__)
#     if not handled:
#         raise   # exception dubara throw hoti hai
# else:
#     cm.__exit__(None, None, None)


# 👉 Yahin pe True / False ka role hai

# Case 1: return False (ya kuch return hi na karo)
# def __exit__(...):
#     return False


# Python dekhta hai: ❌ “Exception handle nahi hui”

# Isliye:

# raise   # exception upar chali jaati hai

# Result:

# Resource close ✔️

# Error print / crash / caller catch karega ✔️

# Program ko pata chalega ki failure hua

# Case 2: return True
# def __exit__(...):
#     return True

# Python samajhta hai: ✅ “Exception handle ho chuki hai”
# Isliye:
# # raise nahi hota
# Result:
# Resource close ✔️
# Error chup jaati hai
# Program normally continue karta hai
# Important misconception (tum yahin phase hue ho)
# “Error print to ho hi jayegi, True/False ka kya matlab?”
# ❌ Galat assumption
# Error print tab hoti hai jab exception propagate hoti hai
# return True → exception propagate nahi hoti
# Isliye:
# no traceback
# no crash
# no caller ko signal


# ----------

# Timer Context Manager

import time


class Timer:
    def __enter__(self):
        self.start = time.time()
        print("Process started")
        return self

    def __exit__(self, exc_type, exc_value, exc_traceback):
        self.end = time.time()
        self.duration = self.end - self.start
        print(f"Duration: {self.duration:.4f} seconds")

        return False # agar kuch error ho to python hi print kare me kuch print nhi kar rha hu isiliye False likha h
    
#     return True → Exception suppress (program crash nahi hoga)
# return False → Exception propagate (program crash hoga)


    
# with Timer():
#     total = sum(range(1000))
#     print("Calculation done")


# ------------


class DatabaseConnection:
    def __init__(self,db_name):
        self.database = db_name
        self.connection = None

    def __enter__(self):
        print(f"connecting to database {self.database}")
        self.connection = f"connected to {self.database}"
        return self.connection
    
    def __exit__(self, exc_type, exc_value, exc_traceback):
        self.connection = f"Disconnected to {self.database}"

        print(f"disconnected to {self.database}")

        return False
    
# with DatabaseConnection("clyster0") as conn:
#     print(f"Using {conn}")


# -----------

# Creating context manager function based

from contextlib import contextmanager


@contextmanager
def file_manager(file_name, mode):
    try:
        file = open(file_name,mode)
        yield file
    finally:
        file.close()

# with file_manager("python/intermediateConcepts/test.txt",'r') as f:
#     for line in f.readlines():
#         print("File: ",line.strip())

    
#     Pehle ek line me summary

# Ye code generator + decorator use karke context manager (with) bana raha hai — bina class likhe.

# @contextmanager kya karta hai?

# Ye decorator Python ko bolta hai:

# “Is function ko with statement ke rules ke hisaab se treat karo”

# Internally Python is function ko __enter__ + __exit__ me convert kar deta hai.

# Is function ke 2 logical parts hote hain
# @contextmanager
# def file_manager(filename, mode):
#     try:
#         file = open(filename, mode)
#         yield file
#     finally:
#         file.close()

# 1️⃣ yield se pehle ka code → __enter__
# 2️⃣ yield ke baad ka code → __exit__
# Ab with ke saath EXACT flow
# with file_manager('test.txt', 'w') as f:
#     f.write('Hello World')

# Step 1: with start hota hai

# Python internally karta hai:

# gen = file_manager('test.txt', 'w')
# f = next(gen)   # yield tak chalta hai


# open() call hota hai

# yield file hota hai

# f ko file mil jaati hai

# Step 2: with block ka code
# f.write('Hello World')

# Step 3: with block end hota hai

# Python automatically karta hai:

# gen.close()  # finally block execute hota hai


# file.close() run hota hai

# Resource safely close

# Agar with block ke andar error aaye?
# with file_manager('test.txt', 'w') as f:
#     1 / 0


# Still:

# finally chalega

# file.close() guaranteed

# Key concept (yaad rakhna)
# Concept	Meaning
# yield	Resource dena
# finally	Cleanup guarantee
# @contextmanager	Generator ko context manager banana
# No return True/False	Python automatically exception propagate karta hai
# Class vs @contextmanager (mental clarity)
# Class version:

# Explicit __enter__, __exit__

# Zyada boilerplate

# Generator version:

# Short

# Clean

# Same behavior

# One-line interview answer

# “@contextmanager lets us write a context manager using a generator where code before yield acts as __enter__ and code after yield acts as __exit__.”



# ---------

# Timer Context Manager
import time
from contextlib import contextmanager


@contextmanager
def timer(operation_name):
    start = time.time()
    try:
        yield
    finally:
        end = time.time()
        print(f"Duration is {end-start:.4f}seconds")

# with timer("db_query"):
#     time.sleep(2)



# -----------

# Aws Session Context FileManager

# import boto3
# from contextlib import contextmanager

# @contextmanager
# def aws_session(region='us-east-1'):
#     """Manage AWS session with proper cleanup"""
#     session = boto3.Session(region_name=region)
#     client = session.client('s3')
#     try:
#         yield client
#     finally:
#         # Cleanup if needed
#         print("AWS session closed")


# with aws_session('us-west-2') as s3:
#     buckets = s3.list_buckets()
#     print(buckets)


# --------

# Docker Container Context Manager

@contextmanager
def docker_container(image, command):
    """Start and cleanup Docker container"""
    import docker
    client = docker.from_env()
    
    # Start container
    container = client.containers.run(
        image, 
        command, 
        detach=True
    )
    
    try:
        yield container
    finally:
        # Always cleanup
        container.stop()
        container.remove()
        print(f"Container {container.short_id} removed")

# Usage
# with docker_container('nginx', 'nginx') as container:
#     print(f"Container {container.short_id} running")
    # Do work
# Container automatically stopped and removed


# -------------

# Directory context Manager

import tempfile
import shutil
from contextlib import contextmanager

@contextmanager
def temp_directory():
    """Create and cleanup temporary directory"""
    temp_dir = tempfile.mkdtemp()
    try:
        yield temp_dir
    finally:
        shutil.rmtree(temp_dir)
        print(f"Cleaned up {temp_dir}")

# Usage
# with temp_directory() as tmpdir:
#     print(f"Working in {tmpdir}")
    # Create files, do work
# Directory automatically deleted


# ----------

# Lock context Manager
import threading

lock = threading.Lock()

# Without context manager
lock.acquire()
try:
    # Critical section
    pass
finally:
    lock.release()

# With context manager (cleaner)
# with lock:
#     # Critical section
#     pass  # Lock automatically released


# --------
# Multiple Context Manager
# Stack multiple context managers
# with open('input.txt', 'r') as infile, open('output.txt', 'w') as outfile:
#     for line in infile:
#         outfile.write(line.upper())



# ----------
# Contextlib utilities

from contextlib import suppress, redirect_stdout
import os

# Suppress specific exceptions
with suppress(FileNotFoundError):
    os.remove('nonexistent.txt')  # No error raised

# Redirect stdout
# with open('output.log', 'w') as f:
#     with redirect_stdout(f):
#         print("This goes to file")