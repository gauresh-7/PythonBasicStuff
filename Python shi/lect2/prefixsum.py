arr=[1,233,4,5,6,7,77,8]
n=len(arr)
pref=[0]*n
pref[0]=arr[0]
for i in range(0, n):
    pref[i]=pref[i-1]+arr[i]
print(pref)