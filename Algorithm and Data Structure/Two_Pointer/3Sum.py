"""
3Sum

Given an integer array nums, find all unique triplets [nums[i], nums[j], nums[k]]
where i, j, and k are distinct indices, such that the three elements sum to zero.

The result must not contain any duplicate triplets.
The order of the output and the order of elements within each triplet does not matter.

Approach: Sort + Two Pointers
  1. Sort the array.
  2. Fix one number nums[i], then use two pointers (left, right) on the rest
     to find pairs that sum to -nums[i].
  3. Skip duplicate values so each triplet appears only once.

Time:  O(n^2)  - sorting is O(n log n), plus an O(n) scan for each i
Space: O(1) extra (not counting the output and sort)
"""

from typing import List


def three_sum(nums: List[int]) -> List[List[int]]:
    nums.sort()
    n = len(nums)
    result = []

    for i in range(n - 2):
        # Smallest number is positive -> no triplet can sum to 0
        if nums[i] > 0:
            break
        # Skip duplicate values for the fixed number
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        left, right = i + 1, n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]

            if total < 0:
                left += 1           # need a bigger sum
            elif total > 0:
                right -= 1          # need a smaller sum
            else:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                # Skip duplicates for the second and third numbers
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

    return result


if __name__ == "__main__":
    print(three_sum([-1, 0, 1, 2, -1, -4]))  # [[-1, -1, 2], [-1, 0, 1]]
    print(three_sum([0, 1, 1]))              # []
    print(three_sum([0, 0, 0]))              # [[0, 0, 0]]
    print(three_sum([-2, 0, 0, 2, 2]))       # [[-2, 0, 2]]
