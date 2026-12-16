def contains_duplicate(nums):
    # Brute force: compare every pair of items          -> O(n²)
    # Better: remember the numbers you have seen in a set -> O(n)
    seen = set()
    for x in nums:
     if x in seen:
      return True
     seen.add(x)
    return False


print(contains_duplicate([1, 2, 3, 1]))
print(contains_duplicate([1, 2, 3, 4]))
