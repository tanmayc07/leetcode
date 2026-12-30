class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        cnts = Counter(arr)
        rl = [it[0] for it in cnts.items() if it[1]==1]
        return rl[k-1] if len(rl)>=k else ""
        

