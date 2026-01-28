#!/bin/python3

import math
import os
import random
import re
import sys



#
# Complete the 'countSubarraysWithSumAndMaxAtMost' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts following parameters:
#  1. INTEGER_ARRAY nums
#  2. LONG_INTEGER k
#  3. LONG_INTEGER M
#
def countSubarraysWithSumAndMaxAtMost(nums, k, M):
    if not nums:
        return 0

    total_count = 0
    segment = []

    for num in nums:
        if num > M:
            # Process the current segment
            if segment:
                total_count += count_subarrays_with_sum(segment, k)
                segment = []
        else:
            segment.append(num)

    # Process any remaining segment
    if segment:
        total_count += count_subarrays_with_sum(segment, k)

    return total_count


# Helper function: counts subarrays with sum == k in a segment
def count_subarrays_with_sum(segment, k):
    count = 0
    prefix_sum = 0
    freq = {0: 1}

    for num in segment:
        prefix_sum += num
        count += freq.get(prefix_sum - k, 0)
        freq[prefix_sum] = freq.get(prefix_sum, 0) + 1

    return count

if __name__ == '__main__':
    nums_count = int(input().strip())

    nums = []

    for _ in range(nums_count):
        nums_item = int(input().strip())
        nums.append(nums_item)

    k = int(input().strip())

    M = int(input().strip())

    result = countSubarraysWithSumAndMaxAtMost(nums, k, M)

    print(result)
