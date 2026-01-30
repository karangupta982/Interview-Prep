## **Dunder Methods Kya Hain?**

**Full Form:** **D**ouble **UNDER**score methods - isliye **Dunder** kehte hain.

**Definition:** Ye special methods hote hain jo Python mein **operator overloading** aur **built-in functions** ko customize karne ke liye use hote hain. Inhe **Magic Methods** bhi kehte hain kyunki ye Python ke "magic" operators ko control karte hain.

---

## **Yaad Rakhne Wali Baatein**

**Dunder = Double Underscore (`__method__`)**  
**Automatically call hote hain** - explicit call nahi karna  
**Operators aur built-in functions ko customize karte hain**  
**Python ko zyada powerful aur flexible banate hain**  

---

**Pehchaan:** Ye methods `__` (double underscore) se start aur end hote hain.  
Examples: `__init__`, `__str__`, `__add__`, `__len__`

**Kyu "Magic" kehte hain?**  
Kyunki jab tum simple operators use karte ho (`+`, `-`, `len()`, `str()`), to internally ye methods automatically call hote hain. Tumhe explicitly call nahi karna padta.

---

## **Basic Concept**

Jab tum likhte ho:
```python
a = 5 + 3
```

Internally Python ye karta hai:
```python
a = (5).__add__(3)
```

Yaani `+` operator actually `__add__()` method ko call kar raha hai!

---

## **Common Dunder Methods**

### **1. Object Creation & Initialization**

#### **`__init__()` - Constructor**
**Kya karta hai:** Object create hone ke turant baad run hota hai. Initial values set karta hai.

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print(f"{name} ka object ban gaya!")

p = Person("Karan", 25)
# Output: Karan ka object ban gaya!
```

#### **`__new__()` - Object Creation**
**Kya karta hai:** Actual object create karta hai (rarely use hota hai).

---

### **2. String Representation**

#### **`__str__()` - User-Friendly String**
**Kya karta hai:** Jab `print()` ya `str()` call karte ho, tab ye method run hota hai.  
**Kiske liye:** End users ke liye readable output.

```python
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    
    def __str__(self):
        return f"{self.title} by {self.author}"

book = Book("Python Guide", "John Doe")
print(book)  # Internally: book.__str__(), print use kiya tha book object par isliye output aaya
# Output: Python Guide by John Doe
```

#### **`__repr__()` - Developer-Friendly String**
**Kya karta hai:** Developers ke liye detailed representation.  
**Kab use hota:** Debugging, console me object print karte waqt.

```python
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    
    def __repr__(self):
        return f"Book(title='{self.title}', author='{self.author}')"

book = Book("Python Guide", "John Doe")
print(repr(book))  # Ya simply console me type karo: book
# Output: Book(title='Python Guide', author='John Doe')
```

**Difference:**
- `__str__()`: Simple, readable - users ke liye
- `__repr__()`: Detailed, technical - developers ke liye

---

### **3. Arithmetic Operators**

#### **`__add__()` - Addition (`+`)**

```python
class Number:
    def __init__(self, value):
        self.value = value
    
    def __add__(self, other):
        return Number(self.value + other.value)
    
    def __str__(self):
        return str(self.value)

n1 = Number(10)
n2 = Number(20)
result = n1 + n2  # Internally: n1.__add__(n2)
print(result)  # 30


class ComplexNumber:
    def __init__(self,real,imaginary):
        self.real = real
        self.imaginary = imaginary

    def __add__(self,other):
        return ComplexNumber(self.real + other.real, self.imaginary + other.imaginary)

    def __str__(self):
        return f"{self.real}i + {self.imaginary}j"
    
a = ComplexNumber(2,3)
b = ComplexNumber(4,5)
print(a+b)


```

**Without `__add__()` kya hoga?**
```python
# result = n1 + n2
# TypeError: unsupported operand type(s) for +: 'Number' and 'Number'
```

#### **Other Arithmetic Methods:**

```python
class Calculator:
    def __init__(self, value):
        self.value = value
    
    def __add__(self, other):      # +
        return self.value + other.value
    
    def __sub__(self, other):      # -
        return self.value - other.value
    
    def __mul__(self, other):      # *
        return self.value * other.value
    
    def __truediv__(self, other):  # /
        return self.value / other.value
    
    def __mod__(self, other):      # %
        return self.value % other.value
    
    def __pow__(self, other):      # **
        return self.value ** other.value

c1 = Calculator(10)
c2 = Calculator(3)
print(c1 + c2)   # 13 (10 + 3)
print(c1 - c2)   # 7  (10 - 3)
print(c1 * c2)   # 30 (10 * 3)
print(c1 / c2)   # 3.33... (10 / 3)
```

---

### **4. Comparison Operators**

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    
    def __eq__(self, other):   # == (Equal to)
        return self.marks == other.marks
    
    def __lt__(self, other):   # < (Less than)
        return self.marks < other.marks
    
    def __gt__(self, other):   # > (Greater than)
        return self.marks > other.marks
    
    def __le__(self, other):   # <= (Less than or equal)
        return self.marks <= other.marks
    
    def __ge__(self, other):   # >= (Greater than or equal)
        return self.marks >= other.marks
    
    def __ne__(self, other):   # != (Not equal)
        return self.marks != other.marks

s1 = Student("Karan", 85)
s2 = Student("Rohan", 90)

print(s1 == s2)  # False (85 == 90)
print(s1 < s2)   # True  (85 < 90)
print(s1 > s2)   # False (85 > 90)
```

**Without comparison methods:**
```python
# print(s1 < s2)
# TypeError: '<' not supported between instances of 'Student' and 'Student'
```

---

### **5. Container/Collection Methods**

#### **`__len__()` - Length**
**Kya karta hai:** `len()` function call karne pe ye run hota hai.

```python
class Playlist:
    def __init__(self):
        self.songs = []
    
    def add_song(self, song):
        self.songs.append(song)
    
    def __len__(self):
        return len(self.songs)

playlist = Playlist()
playlist.add_song("Song 1")
playlist.add_song("Song 2")
print(len(playlist))  # Internally: playlist.__len__()
# Output: 2
```

#### **`__getitem__()` - Indexing (`[]`)**
**Kya karta hai:** Square brackets se access karne pe run hota hai.

```python
class MyList:
    def __init__(self):
        self.items = [10, 20, 30, 40]
    
    def __getitem__(self, index):
        return self.items[index]

ml = MyList()
print(ml[0])  # Internally: ml.__getitem__(0)
# Output: 10
print(ml[2])  # Output: 30
```

#### **`__setitem__()` - Assignment (`[]`)**

```python
class MyList:
    def __init__(self):
        self.items = [10, 20, 30]
    
    def __getitem__(self, index):
        return self.items[index]
    
    def __setitem__(self, index, value):
        self.items[index] = value

ml = MyList()
ml[1] = 99  # Internally: ml.__setitem__(1, 99)
print(ml[1])  # Output: 99
```

---

### **6. Callable Objects**

#### **`__call__()` - Make Object Callable**
**Kya karta hai:** Object ko function ki tarah call kar sakte ho.

```python
class Multiplier:
    def __init__(self, factor):
        self.factor = factor
    
    def __call__(self, number):
        return number * self.factor

multiply_by_5 = Multiplier(5)
print(multiply_by_5(10))  # Object ko function ki tarah call kiya
# Output: 50

multiply_by_3 = Multiplier(3)
print(multiply_by_3(7))   # Output: 21
```

**Without `__call__()`:**
```python
# print(multiply_by_5(10))
# TypeError: 'Multiplier' object is not callable
```

---

## **Complete Example - Vector Class**

Ab tumhare original example ko step-by-step samajhte hain:

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    # Developer ke liye detailed representation
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
    
    # User ke liye simple representation
    def __str__(self):
        return f"<{self.x}, {self.y}>"
    
    # + operator ko customize kiya
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    # len() function ko customize kiya
    def __len__(self):
        # Pythagorean theorem: √(x² + y²)
        return int((self.x**2 + self.y**2)**0.5)
    
    # == operator ko customize kiya
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    # Object ko callable banaya
    def __call__(self):
        return f"Vector magnitude: {len(self)}"

# Usage
v1 = Vector(3, 4)
v2 = Vector(1, 2)

# Addition
print(v1 + v2)  # v1.__add__(v2) → Vector(4, 6)
# Output: Vector(4, 6)  (__repr__ called)

# Length
print(len(v1))  # v1.__len__() → sqrt(3² + 4²) = 5
# Output: 5

# Equality
v3 = Vector(3, 4)
print(v1 == v3)  # v1.__eq__(v3) → True
# Output: True

# Callable
print(v1())  # v1.__call__()
# Output: Vector magnitude: 5

# String representation
print(str(v1))  # v1.__str__()
# Output: <3, 4>

print(repr(v1))  # v1.__repr__()
# Output: Vector(3, 4)
```

---

## **Common Dunder Methods Summary**

| Method | Operator/Function | Kya Karta Hai |
|--------|-------------------|---------------|
| `__init__()` | - | Object initialize |
| `__str__()` | `str()`, `print()` | User-friendly string |
| `__repr__()` | `repr()` | Developer string |
| `__add__()` | `+` | Addition |
| `__sub__()` | `-` | Subtraction |
| `__mul__()` | `*` | Multiplication |
| `__truediv__()` | `/` | Division |
| `__eq__()` | `==` | Equality check |
| `__lt__()` | `<` | Less than |
| `__gt__()` | `>` | Greater than |
| `__len__()` | `len()` | Length/size |
| `__getitem__()` | `[]` | Index access |
| `__setitem__()` | `[] =` | Index assignment |
| `__call__()` | `()` | Callable object |
| `__del__()` | - | Destructor |

---

## **Kyu Use Karte Hain?**

✅ **Natural Syntax:** Objects ko built-in types ki tarah use kar sakte ho  
✅ **Readable Code:** `v1 + v2` zyada readable hai than `v1.add(v2)`  
✅ **Pythonic:** Python ka standard way hai  
✅ **Flexibility:** Operators ka behavior customize kar sakte ho  

---


Samajh aaya? Dunder methods basically Python ko batate hain ki "jab user `+` use kare ya `len()` call kare, to ye karo!"



-----
__init__(), __new__(), __str__(), __add__(), __repr__(), 
