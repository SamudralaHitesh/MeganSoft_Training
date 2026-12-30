# # books = ["Page 1", "Page 2", "Page 3","Page 2"]   # Iterable (the book)
 
# # bookmark = iter(books)                   # Iterator (starts BEFORE Page 1)
# # print(bookmark)
# # print(next(bookmark))   # Gives "Page 1"  (bookmark moves to Page 1)

# # print(next(bookmark))   # Gives "Page 2"  (bookmark moves to Page 2)

# # print(next(bookmark))   # Gives "Page 3"  (bookmark moves to Page 3)
# # books.append("page 4")
# # print(next(bookmark))   # Nothing left! Raises StopIteration
# # print(bookmark)




# def make_numbers():
#     print("  [Step A] Function woke up! Preparing 1...")
#     yield 1
 
#     print("  [Step B] Function resumed! Preparing 2...")
#     yield 2
 
#     print("  [Step C] Function resumed! Preparing 3...")
#     yield 3
 
#     print("  [Step D] No more yields left!")
 
# # 1. Calling the function does NOT run a single line inside it!
# gen = make_numbers()
# print("Generator created:", gen)
 
# # 2. First next() -> runs until the FIRST yield, then FREEZES
# print("Got:", next(gen))
 
# # 3. Second next() -> wakes up AFTER yield 1, runs until yield 2, then FREEZES
# print("Got:", next(gen))
 
# # 4. Third next() -> wakes up AFTER yield 2, runs until yield 3, then FREEZES
# print("Got:", next(gen))




# List Comprehension — EAGER (builds ALL items right now, uses lots of RAM)
squares_list = [x * x for x in range(1_000_000)]
 
# Generator Expression — LAZY (does NOT calculate anything yet, uses ~200 bytes)
squares_gen = (x * x for x in range(1_000_000))