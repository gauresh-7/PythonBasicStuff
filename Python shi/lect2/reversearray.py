array=[1,2,34,445,666,77,885464,66]
maxsum=float("-inf")
currentsum=0
for x in array:
    currentsum=max(currentsum,currentsum+x)
    maxsum=max(currentsum,maxsum)
print(maxsum)