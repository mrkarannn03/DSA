class Solution:
    def minLights(self, lights: list[int]) -> int:

        n=len(lights)
        #difference array technique
        carr=[0]*n          #diff array       cummulative array      +1          -1
        for i in range(n):
            if lights[i] > 0:
                l=max(0,(i-lights[i]))          #1
                r=min(n-1,(i+lights[i]))        #2
                carr[l] +=1
                if (r+1)<n:                     #3
                    carr[r+1] -=1
                
        for i in range(1, n):           #getting light-up range
            carr[i] += carr[i-1]

        count=0

        i=0
        while i<n:          
            if carr[i]==0:              #1 bulb = 3 spaces light
                count+=1
                i+=2
            i+=1
        return count
