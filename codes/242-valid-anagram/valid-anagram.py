class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        # if sorted[s]==sorted[t]:
        #     return True
        # else:
        #     return False


        d={}
        for i in s:
            if i in d:
                d[i]+=1

            else:
                d[i]=1

        e={}
        for i in t:
            if i in e:
                e[i]+=1

            else:
                e[i]=1

        return d==e