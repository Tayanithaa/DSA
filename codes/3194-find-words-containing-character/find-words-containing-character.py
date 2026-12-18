class Solution(object):
    def findWordsContaining(self, words, x):
        """
        :type words: List[str]
        :type x: str
        :rtype: List[int]
        """
        out=[]
        for i in range(len(words)):
            if x in words[i]:
                out.append(i)
        return out