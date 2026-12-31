class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        mydict = dict()
        mydict1 = dict()
        for i in s:
            if i in mydict:
                mydict[i] += 1
            else:
                mydict[i] = 1
        for i in t:
            if i in mydict1:
                mydict1[i] += 1
            else:
                mydict1[i] = 1
        return mydict == mydict1
        
        