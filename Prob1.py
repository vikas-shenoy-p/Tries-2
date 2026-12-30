# class Solution:
#     def wordSquares(self, words: list[str]) -> list[list[str]]:
#         #Method 1 - Brute force: try every sequence of L words (with reuse), check if it's a square at the end
#         #TC O(N^L * L^2) - N^L sequences, each checked in O(L^2). SC O(L) path + recursion (excluding output)

#         def issquare(path): #row k == column k for every k
#             for r in range(l):
#                 for c in range(l):
#                     if path[r][c]!=path[c][r]:
#                         return False
#             return True

#         def dfs(path): #path passed by reference -> same list everywhere, so we pop to undo
#             #base
#             if len(path)==l: #square is full -> check it, then STOP either way
#                 if issquare(path):
#                     res.append(path[:]) #copy: path keeps changing. Strings are immutable -> shallow copy is enough
#                 return
#             #logic
#             for w in words:
#                 path.append(w) #ACTION
#                 dfs(path) #RECURSE
#                 path.pop() #BACKTRACK

#         l=len(words[0])
#         res=[]
#         dfs([])
#         return res
class TrieNode:
    def __init__(self):
        self.children=[None for _ in range(26)] #one slot per letter a-z, index = ord(c)-ord('a')
        self.words=[] #every word that has the prefix ending at this node

class Solution:
    #Word Squares - row k must equal column k. All words have length L, words can be reused
    #Method 2 - Backtracking + TRIE: only try words that start with the required prefix
    #KEY: when choosing row k, its first k letters are already fixed by the rows above:
    #prefix = rows[0][k] + rows[1][k] + ... + rows[k-1][k] (the k-th letter of every row so far)
    #eg rows ["ball","area"] -> row 2 must start with ball[2]+area[2] = "le" -> "lead"
    #every row is checked AS it's placed -> a bad prefix kills the whole branch right away
    #(brute force only checks at the very end, after building all N^L sequences)
    #TC build O(N * L). Search: worst case exponential, ~O(N * 26^L * L), but pruning makes it fast in practice
    #SC O(N * L) for the Trie (each word appears in L nodes' lists) + O(L) recursion

    def insert(self,word): #add word to the list of every node on its path
        curr=self.root
        for c in word:
            index=ord(c)-ord('a')
            if not curr.children[index]:
                curr.children[index]=TrieNode()
            curr=curr.children[index]
            curr.words.append(word) #word has the prefix ending at this node

    def search(self,prefix): #all words starting with prefix
        curr=self.root
        for c in prefix:
            index=ord(c)-ord('a')
            if not curr.children[index]: #no word has this prefix -> dead end, prune
                return []
            curr=curr.children[index]
        return curr.words #after walking the WHOLE prefix

    def dfs(self,path): #path passed by reference -> same list everywhere, so we pop to undo
        #base
        if len(path)==self.L: #all L rows placed -> valid square (every row was checked as it was placed)
            self.res.append(path[:]) #copy: path keeps changing
            return

        #logic
        idx=len(path) #row we're filling now
        prefix=''
        for s in path: #k-th letter of every row so far = column k so far
            prefix+=s[idx]

        for word in self.search(prefix): #only words that keep the square valid
            path.append(word) #ACTION
            self.dfs(path) #RECURSE
            path.pop() #BACKTRACK

    def wordSquares(self, words):
        self.root=TrieNode() #() -> an actual node, not the class
        self.res=[]
        self.L=len(words[0]) #stored on self so dfs (a different method) can see it

        for word in words:
            self.insert(word)

        #row 0 is picked here: it has NO prefix (nothing above it), and search("") would return
        #root.words, which is empty (insert only fills nodes BELOW the root). So dfs always starts at row 1
        path=[]
        for word in words: #row 0 can be any word
            path.append(word) #ACTION
            self.dfs(path) #RECURSE (rows 1..L-1)
            path.pop() #BACKTRACK
        return self.res
