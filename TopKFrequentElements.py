import heapq
from collections import Counter

def topKFrequent(nums, k):
    cnt = Counter(nums)
    return [x for x,_ in heapq.nlargest(k, cnt.items(), key=lambda x: x[1])]
