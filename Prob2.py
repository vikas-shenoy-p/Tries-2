#Method 1 - 2 pointer - TC O(N*l) -> N is number of queries and l is avg len of all queries, SC O(1) besides output
class Solution:
    def camelMatch(self, queries: List[str], pattern: str) -> List[bool]:
        res = [False for _ in range(len(queries))] #one slot per query, default False
        for i in range(len(queries)): #i = index of the current query in res
            query = queries[i]
            pp = 0 #reset pattern pointer to 0
            for qc in query: #for each char in query
                if pp < len(pattern) and qc == pattern[pp]: #pattern not used up yet and qc matches its current char -> move pp
                    pp += 1
                    if pp == len(pattern): #whole pattern matched -> True (an uppercase later can still flip it back)
                        res[i] = True
                elif qc.isupper(): #uppercase that isn't the next pattern char -> can't be an inserted letter -> False, stop
                    res[i] = False
                    break
                #else: lowercase that isn't the next pattern char -> an inserted letter, skip it
        return res
