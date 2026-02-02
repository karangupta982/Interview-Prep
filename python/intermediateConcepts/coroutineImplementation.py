def generator(val):
    yield val

def coroutine():
    received = yield
    print("received val", received)

# coro = coroutine()

# next(coro)
# coro.send(10)

# StopIteration occurs because after coro.send(10) the coroutine reaches the end of the function, and Python raises StopIteration to signal generator completion.

# ------------

def simple_coroutine():
    print("coroutine started")
    while True:
        x = yield
        print(f"Received: {x}")

# coro = simple_coroutine()

# next(coro)
# coro.send(10)
# coro.send([12,2,3])
# coro.close()

# --------

# Calculating running average

def running_average():
    total = 0
    count = 0
    average = None
    while True:
        val = yield average # Average return karo, naya value lo
        total += val
        count += 1
        average = total/count
        print("average: ", average)

# avg = running_average()
# next(avg)

# print(avg.send(1))
# avg.send(2)
# avg.send(3)

# -----------


def search(pattern):
    print(f"Looking for pattern: {pattern}")
    while True:
        line  = yield
        if pattern in line:
            print(f"Found {pattern} in given text")

# grep = search("python")
# next(grep)

# grep.send("I am learning python fundamentals")
# grep.send("I know c++ and java script as well")


# -------------


def two_way():
    count = 0
    while True:
        received = yield count  # count return karo, naya value lo
        count += received

# coro = two_way()
# next(coro)  # Prime # here it return 0 since count = 0

# print(coro.send(5))   # 5 (0 + 5)
# print(coro.send(10))  # 15 (5 + 10)
# print(coro.send(3))   # 18 (15 + 3)

# when next(coro)-> yield 0 => return 0 and pauses since no value is send for yield

# when coro.send(5) -> now yield gets resume and received = 5 then count = 0+5 then yield 5 => return 5 and then again pauses

# when coro.send(10) -> yield gets resume and received = 10 then count = 5+10 then yield 15 => returns 15 then again pauses

# in this way loop continues

# -----------

# prime matlab = next(coro)
# Har coroutine ko prime karna padta h taki yield tak pahuch jaye or value accept kar sake

# Solution: Decorator se auto-prime

def coroutine_primer(func):
    def wrapper(*args,**kwargs):
        coro = func(*args,**kwargs)
        next(coro)
        return coro
    return wrapper

@coroutine_primer
def auto_primed():
    while True:
        x = yield
        print(f"Got: {x}")

# coro = auto_primed()
# coro.send("Hello")

# -----------

@coroutine_primer
def producer(coro_filter):
    for i in range(5):
        coro_filter.send(i)

@coroutine_primer
def coro_filter(coro_printer):
    while True:
        val = yield
        if val%2 == 0:
            coro_printer.send(val)
        
@coroutine_primer
def coro_printer():
    while True:
        val = yield
        print("Final val",val)


# print_coro = coro_printer()
# filter_coro = coro_filter(print_coro)
# producer(filter_coro)

# -------------

# Real-world logging system

@coroutine_primer
def logger(filename):
    with open(filename,'w') as f:
        while True:
            message = yield
            f.write(message + '\n')

@coroutine_primer
def error_filter(target):
    while True:
        message = yield
        if "error" in message:
            target.send(message)

@coroutine_primer
def broadcaster(targets):
    while True:
        message = yield
        for target in targets:
            target.send(message)

file_logger = logger('app.log')
error_logger = logger('errors.log')
error_filter_coro = error_filter(error_logger)

broadcast = broadcaster([file_logger, error_logger])

# broadcast.send("error: application failed to start")



