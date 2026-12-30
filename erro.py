"""nums = [1, 2, 3, 4, 5, 6]
# --- Traditional Loop (4 lines) ---
evens_sq = []
for n in nums:
    if n % 2 == 0:
        evens_sq.append(n * n)

print(evens_sq)
"""




# --- List Comprehension (1 line) ---
evens_sq = [n * n for n in nums if n % 2 == 0]
print(evens_sq)   # [4, 16, 36]
"""# --- Dict Comprehension ---
square_map = {n: n * n for n in nums if n % 2 == 0}
print(square_map) # {2: 4, 4: 16, 6: 36}
# --- Set Comprehension (auto-deduplicates!) ---
words = ["Python", "SQL", "python", "GenAI", "sql"]
unique_lower = {w.lower() for w in words}
print(unique_lower) # {'python', 'sql', 'genai'}"""
 