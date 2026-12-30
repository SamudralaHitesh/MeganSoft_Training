import sys
 
# List Comprehension (Eager — builds all 1,000,000 items in RAM immediately)
list_comp = [x * x for x in range(10)]
print(list_comp)
# Generator Expression (Lazy — builds a tiny recipe object, ~200 bytes!)
gen_expr = (x * x for x in range(10))
 
print("List size (bytes):", sys.getsizeof(list_comp))  # ~8,448,728 bytes (~8.4 MB)
print("Gen size  (bytes):", sys.getsizeof(gen_expr))   # ~200 bytes!