from typing import List

def topkfrequent(nums: List[int], k: int) -> List[int]:
    freq = {}

    for num in nums:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1

    items = list(freq.items())

    items.sort(key=lambda x: (-x[1], x[0]))
    
    result = []
    for i in range(k):
        result.append(items[i][0])

    return result
