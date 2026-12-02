class Solution:

    def encode(self, strs: List[str]) -> str:
        res=[]
        for element in strs :
            res.append(str(len(element)))
            res.append("#")
            res.append(element)
        return "".join(res)


    def decode(self, s: str) -> List[str]:
        res=[]
        i=j=0
        while i<len(s) :
            while s[j]!= "#":
                j+=1
            num=int(s[i:j])
            i=j+1
            j=i+num
            res.append(s[i:j])
            i=j
        return res



        