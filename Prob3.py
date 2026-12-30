class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #1. Hashmap - Time O(nlogn) and space O(n)
        # h={}
        # for n in nums:
        #     h[n]=h.get(n,0)+1 #count map
        
        # res=sorted(h.items(),key=lambda x:x[1],reverse=True) #sort it based on value in reverse so you have biggest val upfront
        # result=[]
        # for ele,val in res[:k]: #get k number of ele in result
        #     result.append(ele)
        # return result


        #2. Heaps - Time O(nlogk) and space O(n)
        #use min heap to push, then when len of minheap is more than k pop ele, in the end k top will be there, put it in the arr and return
        # h=[]
        # m={}
        # for n in nums:
        #     m[n]=m.get(n,0)+1  #count map
        # for key,val in m.items():
        #     heapq.heappush(h,(val,key)) #val 1st in tuple
        #     if len(h)>k:
        #         heapq.heappop(h)
        # for val,key in h:
        #   res.append(key)
        # return res
        

        #3. Variation of Bucket sort - O(n) time and space
        freq=[[] for _ in range(len(nums)+1)] #max occurence is len(nums)-> entire array is just 1s
        m={}
        for n in nums:
            m[n]=m.get(n,0)+1 #count map
        res=[]
        for key,val in m.items(): #put ele in the respective buckets
            freq[val].append(key)
        
        for i in reversed(range(len(nums)+1)):#we need highest so start from last index
            for val in freq[i]:
                res.append(val)
                if len(res)==k:
                    return res
            

        

        
        
