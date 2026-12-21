class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        # og=n
        # sum=0
        # if sum!=1:
        #     while n>=1:
        #         new=n%10
        #         sum+=new**2
        #         n=n//10       
            
            
        # if sum==1:
        #     return True
        # else: 
        #     return False
        s=set()

        while n!=1:
            if n in s:
                return False
            s.add(n)
            total=0
            while n>0:
                new=n%10
                total+= new**2
                n=n//10
            n=total

        return True

        
                