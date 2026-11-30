"""
DSA — Two Sum
Pattern: Arrays
Approach: Brute force (nested loops)

Write the function two_sum(nums, target) below.
Return the indices of the two numbers that add up to target.

Tests are at the bottom — uncomment them once your function works.
"""


def two_sum(nums, target):
    ...
    # TODO: write your brute-force solution here
    # Hint: try every pair of indices (i, j) with i < j.
    for index,number in enumerate(nums):
        for index1 in range(index+1, len(nums)):
            if number + nums[index1]== target:
                return [index,index1]



if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))   # expected [0, 1]
    print(two_sum([3, 2, 4], 6))        # expected [1, 2]
    print(two_sum([3, 3], 6))           # expected [0, 1]
