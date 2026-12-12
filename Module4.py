import math
import os

# ==============================================================================
# Module 4 - All 5 Python Programs
# ==============================================================================

# ------------------------------------------------------------------------------
# 1. Classes and Objects: Calculate the Area of a Circle
# ------------------------------------------------------------------------------
class cse:
    def mech(self, r):
        area = math.pi * r * r
        print(f"Area of the circle: {area:.2f}")


def q1_area_of_circle():
    print("--- 1. Area of a Circle ---")
    r = float(input("Enter the radius of the circle: "))
    obj = cse()
    obj.mech(r)


# ------------------------------------------------------------------------------
# 2. Dictionary- Merging Two Dictionaries
# ------------------------------------------------------------------------------
def merge(dict1, dict2):
    return {**dict1, **dict2}


def q2_merge_dictionaries():
    print("\n--- 2. Merging Two Dictionaries ---")
    dict1 = {'a': 10, 'b': 20}
    dict2 = {'b': 30, 'c': 40}
    print("dict1:", dict1)
    print("dict2:", dict2)
    print("Merged dictionary:", merge(dict1, dict2))


# ------------------------------------------------------------------------------
# 3. Dictionary-Sort a Dictionary by Keys and Values
# ------------------------------------------------------------------------------
def q3_sort_dictionary():
    print("\n--- 3. Sort Dictionary by Keys and Values ---")
    dictionary = {'banana': 'yellow', 'apple': 'red', 'grape': 'purple', 'kiwi': 'green'}
    sorted_by_keys = dict(sorted(dictionary.items()))
    sorted_by_values = dict(sorted(dictionary.items(), key=lambda item: item[1]))
    print("Original Dictionary:", dictionary)
    print("Sorted by Keys:", sorted_by_keys)
    print("Sorted by Values:", sorted_by_values)


# ------------------------------------------------------------------------------
# 4. Exception Handling: Avoiding Index Errors
# ------------------------------------------------------------------------------
def q4_exception_handling():
    print("\n--- 4. Avoiding Index Errors ---")
    list1 = [10, 20, 30]
    try:
        print(list1[5])
    except IndexError:
        print("You're out of list range")


# ------------------------------------------------------------------------------
# 5. File Handling : Count Lines Not Starting with 'T'
# ------------------------------------------------------------------------------
def q5_count_lines_not_starting_with_T():
    print("\n--- 5. Count Lines Not Starting with 'T' ---")
    filename = "story.txt"
    if not os.path.exists(filename):
        with open(filename, "w") as f:
            f.write(
                "A boy is playing there.\n"
                "There is a playground.\n"
                "An aeroplane is in the sky.\n"
                "The sky is pink.\n"
                "Alphabets and numbers are allowed in the password.\n"
            )
    count = 0
    with open(filename, "r") as f:
        for line in f:
            if line and line[0] != 'T':
                count += 1
    print("Number of lines not starting with 'T':", count)


if __name__ == "__main__":
    q1_area_of_circle()
    q2_merge_dictionaries()
    q3_sort_dictionary()
    q4_exception_handling()
    q5_count_lines_not_starting_with_T()
