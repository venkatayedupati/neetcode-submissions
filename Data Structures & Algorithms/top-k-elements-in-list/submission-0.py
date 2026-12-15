class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums) + 1)]

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        for n, c in count.items():  # it return the key value pair
            freq[c].append(n) # insert the c is index and n is value

        res =[]  # result output
        for i in range(len(freq) - 1, 0, -1):  #start last and until 0 and decrement descending order
            for n in freq[i]: 
                res.append(n)
                if len(res) == k:
                    return res
        