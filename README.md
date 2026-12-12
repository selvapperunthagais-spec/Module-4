# Module 4 - Classes, Dictionaries, Exceptions & File Handling

All 5 completed Python programs are combined in [`Module4.py`](./Module4.py), with full record solutions and output screenshots below.

---

## 1. Classes and Objects - Calculate the Area of a Circle

### Aim
To write a Python program using class `cse` and method `mech` to calculate the area of a circle.

### Algorithm
- Define class `cse` with method `mech(self, r)` computing `pi * r * r`.
- Read radius from user, instantiate `cse()`, and call `mech(r)`.

### Program
```python
import math

class cse:
    def mech(self, r):
        area = math.pi * r * r
        print(f"Area of the circle: {area:.2f}")

r = float(input("Enter the radius of the circle: "))
obj = cse()
obj.mech(r)
```

### Output
![1. Classes and Objects - Calculate the Area of a Circle Output](./M4_output1.png)

### Result
The area of the circle was calculated using classes and objects successfully.

---

## 2. Dictionary - Merging Two Dictionaries

### Aim
To write a Python program that merges two dictionaries using the `**` unpacking operator.

### Algorithm
- Define `dict1` and `dict2`.
- Define `merge(dict1, dict2)` returning `{**dict1, **dict2}` and print the result.

### Program
```python
def merge(dict1, dict2):
    return {**dict1, **dict2}

dict1 = {'a': 10, 'b': 20}
dict2 = {'b': 30, 'c': 40}
print("dict1:", dict1)
print("dict2:", dict2)
print("Merged dictionary:", merge(dict1, dict2))
```

### Output
![2. Dictionary - Merging Two Dictionaries Output](./M4_output2.png)

### Result
The two dictionaries were merged and displayed successfully.

---

## 3. Dictionary - Sort a Dictionary by Keys and Values

### Aim
To write a Python program that sorts a dictionary alphabetically by keys and by values.

### Algorithm
- Define a dictionary with key-value pairs.
- Sort by keys using `sorted(dictionary.items())`.
- Sort by values using `sorted(dictionary.items(), key=lambda item: item[1])`.

### Program
```python
dictionary = {'banana': 'yellow', 'apple': 'red', 'grape': 'purple', 'kiwi': 'green'}
sorted_by_keys = dict(sorted(dictionary.items()))
sorted_by_values = dict(sorted(dictionary.items(), key=lambda item: item[1]))
print("Original Dictionary:", dictionary)
print("Sorted by Keys:", sorted_by_keys)
print("Sorted by Values:", sorted_by_values)
```

### Output
![3. Dictionary - Sort a Dictionary by Keys and Values Output](./M4_output3.png)

### Result
The dictionary was sorted by keys and values successfully.

---

## 4. Exception Handling - Avoiding Index Errors

### Aim
To write a Python program that catches an `IndexError` when accessing an out-of-range list index.

### Algorithm
- Define `list1` and access `list1[5]` inside a `try` block.
- Catch `IndexError` in `except` and print `"You're out of list range"`.

### Program
```python
list1 = [10, 20, 30]
try:
    print(list1[5])
except IndexError:
    print("You're out of list range")
```

### Output
![4. Exception Handling - Avoiding Index Errors Output](./M4_output4.png)

### Result
The `IndexError` exception was handled cleanly.

---

## 5. File Handling - Count Lines Not Starting with 'T'

### Aim
To write a Python program that counts the number of lines in `story.txt` that do not start with `'T'`.

### Algorithm
- Open `story.txt` in read mode and initialize `count = 0`.
- For each line, increment `count` if the first character is not `'T'`.
- Print the final count.

### Program
```python
count = 0
with open("story.txt", "r") as f:
    for line in f:
        if line and line[0] != 'T':
            count += 1
print("Number of lines not starting with 'T':", count)
```

### Output
![5. File Handling - Count Lines Not Starting with 'T' Output](./M4_output5.png)

### Result
The lines not starting with `'T'` in `story.txt` were counted successfully.

---
