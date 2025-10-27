def kadane(array):
    currentSum=maxSum=array[0]
    for num in array[1:]:
        currentSum=max(num,currentSum+num)
        maxSum=max(maxSum,currentSum)
    return maxSum
a=[123,4445,6666,777,8888,3324324]
print(kadane(a))