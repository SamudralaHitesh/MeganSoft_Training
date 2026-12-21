
# 1. LIST - NETFLIX WATCHLIST

# Scenario: Hitesh creates a Netflix watchlist containing his favourite movies.
# He wants to combine multiple watchlists, add new movies, remove watched movies,
# update movie names, search for movies, sort them alphabetically,
# and create a backup of his watchlist.

watchlist1 = ["RRR", "Pushpa", "Bahubali"]
watchlist2 = ["Asmp", "Pokiri", "Dookudu"]

watchlist = watchlist1 + watchlist2
print(watchlist)

watchlist.append("Salaar")
print(watchlist)

watchlist.extend(["Devara", "Kalki"])
print(watchlist)

watchlist.insert(1, "Jersey")
print(watchlist)

watchlist.remove("Pushpa")
print(watchlist)

watchlist.pop()
print(watchlist)

watchlist[0] = "RRR 2"
print(watchlist)

print(watchlist.index("Jersey"))

print(watchlist.count("Jersey"))

print(len(watchlist))

print("Salaar" in watchlist)

watchlist.sort()
print(watchlist)

watchlist.reverse()
print(watchlist)

new_watchlist = watchlist.copy()
print(new_watchlist)

watchlist.clear()
print(watchlist)


"""
WHY NOT TUPLE?
1. Tuple is immutable, so we cannot add or remove movies.
2. Cannot update existing movie names.
3. Not suitable for a watchlist that changes frequently.

WHY NOT SET?
1. Set does not guarantee insertion order.
2. Set does not support indexing or slicing.
3. Automatically removes duplicate movies.
4. Cannot insert a movie at a specific position.
5. Cannot use sort() or reverse() to rearrange the original set.

WHY NOT DICTIONARY?
1. Dictionary stores data in key-value pairs.
2. We need keys to identify movies, which is unnecessary here.
3. Our requirement only needs a collection of movie names.
4. Dictionary introduces unnecessary key management.

WHY LIST?
1. Stores multiple movie names.
2. Maintains insertion order.
3. Allows duplicate movies.
4. Supports adding and removing movies.
5. Allows updating existing movie names.
6. Supports indexing and slicing.
7. Supports sorting and reversing.
"""


# 2. TUPLE - RAILWAY TICKET BOOKING

# Scenario: Railway ticket details are stored together as one fixed record.
# The passenger can view ticket details but should not accidentally modify them.

ticket = (101, "Hitesh", 12760, 500)

print(ticket.count(500))

print(ticket.index(12760))

print(len(ticket))

print(min((101, 12760, 500)))

print(max((101, 12760, 500)))

print(sum((101, 12760, 500)))

print(sorted(ticket[0:1] + ticket[2:4]))

print(tuple([10, 20, 30]))

print(any(ticket))

print(all(ticket))

print(ticket[0])

print(ticket[-1])

print(ticket[0:2])

new_ticket = ticket + (2026,)
print(new_ticket)

print(ticket * 2)


"""
WHY TUPLE?
1. Ticket information is stored together as one record.
2. Each element has a fixed position.
3. We don't want accidental modifications to the original record.
4. It maintains insertion order.
5. It allows different data types, such as integers and strings.

WHY NOT LIST?
1. List allows modification.
2. Passenger details can accidentally be changed.
3. New elements can be added or removed.

WHY NOT SET?
1. Set does not guarantee insertion order.
2. Set does not support indexing.
3. We cannot access passenger details using ticket[1].
4. It does not preserve duplicate values.

WHY NOT DICTIONARY?
1. It allows values to be updated.
2. It allows new key-value pairs to be added.
3. It is designed for accessing information using keys.
"""


# 3. SET - ONLINE EXAM STUDENT SUBMISSIONS

# Scenario: An online exam system tracks students who have submitted their exams.
# A student should be counted only once, even if they click Submit multiple times.

student_ids = {101, 102, 103}

student_ids.add(104)
print(student_ids)

student_ids.update([105, 106])
print(student_ids)

student_ids.remove(102)
print(student_ids)

student_ids.discard(110)
print(student_ids)

student_ids.pop()
print(student_ids)

new_students = student_ids.copy()
print(new_students)

other_students = {103, 104, 105}

print(student_ids.union(other_students))

print(student_ids.intersection(other_students))

print(student_ids.difference(other_students))

print(student_ids.symmetric_difference(other_students))

print(student_ids.issubset(other_students))

print(student_ids.isdisjoint(other_students))

print(len(student_ids))

print(101 in student_ids)

student_ids.clear()
print(student_ids)


"""
WHY SET?
1. Automatically removes duplicates.
2. Allows adding new student IDs.
3. Perfect for tracking unique submissions.

WHY NOT LIST?
1. Allows duplicate values.
2. Same student can appear multiple times.
3. Not suitable when uniqueness is required by default.

WHY NOT TUPLE?
1. Allows duplicate values.
2. Cannot add or remove elements.
3. Immutable (cannot be modified).
4. Not suitable for continuously updating submissions.

WHY NOT DICTIONARY?
1. Dictionary uses key-value pairs.
2. But here, we only need to store student IDs.
3. Dictionary is useful when we need additional details like student name,
   submission status, marks, etc.
"""


# 4. DICTIONARY - COLLEGE STUDENT RECORDS

# Scenario: A college maintains student records using student ID as a unique identifier.
# Each student has a name, age, and course.
# If the same student ID is entered again, the existing record gets updated.

students = {
    101: {"name": "Hitesh", "age": 21, "course": "Python"},
    102: {"name": "Rahul", "age": 22, "course": "Java"},
    103: {"name": "Shiva", "age": 20, "course": "SQL"}
}

students[104] = {"name": "Arjun", "age": 21, "course": "GenAI"}
print(students)

students.update({
    105: {"name": "Bob", "age": 22, "course": "Python"}
})
print(students)

print(students.get(101))

print(students.keys())

print(students.values())

print(students.items())

students[101] = {"name": "Hitesh", "age": 22, "course": "GenAI"}
print(students)

students[101]["age"] = 23
print(students)

students.pop(102)
print(students)

students.popitem()
print(students)

new_students = students.copy()
print(new_students)

print(101 in students)

print(len(students))

students.setdefault(
    106,
    {"name": "Kiran", "age": 21, "course": "SQL"}
)
print(students)

students.clear()
print(students)


"""
WHY DICTIONARY?
1. Stores data in key-value pairs.
2. Student ID acts as a unique key.
3. Duplicate keys are not allowed.
4. Easy to access and update student details.

WHY NOT LIST?
1. Allows duplicate values.
2. Uses indexes instead of student IDs as keys.
3. Difficult to manage records using unique IDs directly.

WHY NOT TUPLE?
1. Allows duplicate values.
2. Cannot add or remove student records.
3. Immutable (cannot modify existing records).
4. Not suitable for a system where student details change.

WHY NOT SET?
1. Stores only unique values.
2. Does not support key-value pairs.
3. Cannot directly associate student IDs with names.
4. Does not support indexing.
"""

