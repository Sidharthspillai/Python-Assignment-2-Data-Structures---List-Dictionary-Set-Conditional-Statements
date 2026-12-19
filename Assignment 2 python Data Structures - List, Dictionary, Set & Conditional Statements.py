# Python Assignment 2

# Create the lists
age_list = [24, 25, 26, 27, 28]
name_list = ["Sidharth", "Lebin", "Varun", "Arun", "Kiran"]

# 2. List Operations and Modifications

# a. Append Yazhini
name_list.append("Yazhini")
print(name_list)

# b. Insert 30 at index 2
age_list.insert(2, 30)
print(age_list)

# c. Remove Yazhini
name_list.remove("Yazhini")
print(name_list)

# d. Remove the last element
age_list.pop()
print(age_list)

# e. Extend the age list
age_list.extend([29, 30, 26])
print(age_list)

# f. Sort in descending order
age_list.sort(reverse=True)
print(age_list)

# g. Find maximum, minimum and sum
print("Maximum age:", max(age_list))
print("Minimum age:", min(age_list))
print("Sum of ages:", sum(age_list))

# 3. Accessing List Elements

# a. Print the first element
print(name_list[0])

# b. Print the last element
print(name_list[-1])

# c. Print elements from index 2 to index 4
print(name_list[2:5])

# d. Print elements in reverse order
print(name_list[::-1])

# 4. Dictionary Creation and Modification

# a. Create a dictionary with five students
student_marks = {
    "Sidharth": 85,
    "Lebin": 76,
    "Varun": 91,
    "Arun": 68,
    "Kiran": 88
}

# b. Access a specific student's mark
print(student_marks["Sidharth"])

# c. Add a new student
student_marks["Janani"] = 80

# d. Update an existing student's mark
student_marks["Lebin"] = 82

# e. Print all keys, values and items
print(student_marks.keys())
print(student_marks.values())
print(student_marks.items())

# 5. Set Operations

# a. Create a set
my_set = set(['a', 'e', 'i', 'o', 'u', 'a', 'a', 'i'])
print(my_set)

# Explanation: Sets automatically remove duplicate
# values and store only unique elements.

# b. Attempt to change an element
try:
    my_set[4] = 's'
except TypeError:
    print("TypeError: Sets do not support indexing.")

# Explanation: Sets are unordered, so elements
# cannot be modified using an index.

# c. Create two sets
set1 = {1, 3, 5, 7, 9}
set2 = {2, 3, 5, 8, 10}

# d. Find union and intersection
print("Union:", set1.union(set2))
print("Intersection:", set1.intersection(set2))

# 6. Operators and Conditional Statements

# Performance Category Program

score = float(input("Enter your score (0 to 10): "))

if score < 0 or score > 10:
    print("Invalid score. Enter a score between 0 and 10.")

elif score > 7:
    print("Above Average: Excellent work! Keep it up.")

elif score >= 4:
    print("Average: Good effort! Keep practicing, there's room for improvement.")

else:
    print("Below Average: Consistent practice will lead to better results.")