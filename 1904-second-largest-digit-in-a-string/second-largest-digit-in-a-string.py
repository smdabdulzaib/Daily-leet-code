class Solution:
    def secondHighest(self, s: str) -> int:
        result=[]
        for i in s:
            if i.isdigit():
                if int(i) not in result:

                    result.append(int(i))
        result.sort(reverse=True)
        if len(result)<2:
            return -1
        return result [1]

                