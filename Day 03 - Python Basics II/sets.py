# Sets --> Mutable unordered collection of unique elements
# example: {1, 2, 3, 4}

# Creating a set
print("\n-----Creating a set-----")
nums1 = {1,2,3,4}
nums2 = set([1,2,3,4])
nums3 = set((1,2,3,4))
print(nums1)
print(nums2)
print(nums3)

nums = {1,}
print(type(nums))
print(nums)

# no duplicate values allowed
print("\n-----No duplicate values allowed-----")
nums = {1,2,2,3,4,4,5}
print(nums)

# True is 1 and False is 0
print("\n-----True is 1 and False is 0-----")
bool_set = {True, False, 1, 0} # True is duplicate of 1 and False is duplicate of 0
print(bool_set)

# check is if the value is present in the set
print("\n-----Check if value is present in the set-----")
nums = {1,2,3,4,5}
print(3 in nums)
print(6 in nums)
print(6 not in nums)
print(3 not in nums)

# Adding elements to a set
print("\n-----Adding elements to a set-----")
nums = {1,2,3}
nums.add(4)
print(nums)

nums.add(2) # duplicate value, will not be added
print(nums)

nums.update([5,6,7])
print(nums)

more = set([8,9])
nums.update(more)
print(nums)

# Removing elements from a set
print("\n-----Removing elements from a set-----")
nums = {1,2,3,4,5}
nums.remove(3)
print(nums)

nums.discard(4)
print(nums)

nums.discard(10) # does not raise an error if the element is not found
print(nums)

popped_value = nums.pop() # removes and returns an arbitrary element
print("Popped value:", popped_value)
print(nums)

nums.clear() # removes all elements from the set
print(nums)

# Set operations
print("\n-----Set operations-----")
setA = {1,2,3,4}
setB = {3,4,5,6}
# Union
print("Union:", setA | setB)
print("Union using method:", setA.union(setB))
# Intersection
print("Intersection:", setA & setB)
print("Intersection using method:", setA.intersection(setB))
# Difference
print("Difference (setA - setB):", setA - setB)
print("Difference using method (setA - setB):", setA.difference(setB))
# Symmetric Difference
print("Symmetric Difference:", setA ^ setB)
print("Symmetric Difference using method:", setA.symmetric_difference(setB))
# Subset and Superset
print("Is setA a subset of setB?", setA.issubset(setB))
print("Is setA a superset of setB?", setA.issuperset(setB))
# Disjoint
setC = {7,8}
print("Are setA and setC disjoint?", setA.isdisjoint(setC)) 

