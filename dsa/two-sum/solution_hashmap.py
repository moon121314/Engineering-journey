"""
DSA — Two Sum
Pattern: Arrays + Hashmap
Approach: One-pass hashmap

Write two_sum(nums, target) below.
Return [i, j] where nums[i] + nums[j] == target.

Rules:
- One pass, O(n) time, O(n) space.
- Use a dict called `seen`. Key = number, value = index.
- For each number: check if (target - number) is already in `seen`.
  - If yes → return [seen[target - number], current_index].
  - If no  → add number to `seen` with its index, move on.
"""


def two_sum(nums, target):
    seen = {}
    # TODO: write the one-pass solution
    for index,num in enumerate(nums):
        needed = target - num
        if needed in seen:
            return [seen[needed],index]

        seen[num] = index


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
    print(two_sum([3, 2, 4], 6))  # [1, 2]
    print(two_sum([3, 3], 6))  # [0, 1]
