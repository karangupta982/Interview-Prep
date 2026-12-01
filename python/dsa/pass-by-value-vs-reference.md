Python strictly uses neither traditional pass-by-value nor traditional pass-by-reference; instead, it uses pass-by-object-reference (also known as pass-by-assignment). [1, 2] 
In Python, variables are not boxes that hold data—they are labels (names) attached to objects in memory. When you pass an argument to a function, Python passes a reference to that object. Whether the original variable outside the function changes depends on whether the object is mutable or immutable, and whether you mutate it or reassign it. [1, 2, 3, 4] 
------------------------------
## 1. Immutable Objects (Behaves like Pass-by-Value)
Immutable objects—such as int, float, str, bool, and tuple—cannot be changed after they are created. [5] 
If you try to modify an immutable object inside a function, Python creates a brand-new object in memory and attaches the local parameter name to it. The original variable outside the function stays untouched. [1, 3, 5] 

```code
def update_number(num):
    num = num + 10  # Creates a new integer object (15) and rebinds 'num'
    print("Inside function:", num)
x = 5
update_number(x)
print("Outside function:", x)

Output:
Inside function: 15
Outside function: 5
```
------------------------------
## 2. Mutable Objects (Behaves like Pass-by-Reference)
Mutable objects—such as list, dict, and set—can be altered in place. [2, 5] 
When you pass a mutable object into a function, both the outside variable and the inside parameter point to the exact same object in memory. If you modify the object in place (e.g., using .append()), the change is visible outside the function. [2, 6] 

```
def add_item(items):
    items.append("banana")  # Modifies the shared list in place
    print("Inside function:", items)
fruits = ["apple"]
add_item(fruits)
print("Outside function:", fruits)

Output:
Inside function: ['apple', 'banana']
Outside function: ['apple', 'banana']

```
------------------------------
## 3. The Reassignment Trap
Even with mutable objects, reassignment (=) breaks the link to the original object. Assigning a new value to the parameter inside the function points that local name to a completely new object without affecting the caller's variable. [1, 3] 

```code
def replace_list(items):
    items = ["orange", "grape"]  # Rebinds 'items' to a brand-new list
    print("Inside function:", items)
fruits = ["apple"]
replace_list(fruits)
print("Outside function:", fruits)

output: 
Inside function: ['orange', 'grape']
Outside function: ['apple']

```
