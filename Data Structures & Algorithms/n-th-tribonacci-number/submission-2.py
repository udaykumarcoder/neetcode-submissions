class Solution:
    def tribonacci(self, n: int) -> int:
        t0=0
        t1=1
        t2=1
        if n==0:
            return 0
        
        for i in range(n-3,-1,-1):
            temp1=t2
            temp2=t1
            t2=t0+t1+t2
            t1=temp1
            t0=temp2
        return t2

        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # t=[0,1,1]
        # if n<3:
        #     return t[n]
        
        # for i in range(3,n+1):
        #     t[0],t[1],t[2]=t[1],t[2],sum(t)
        # return t[2]