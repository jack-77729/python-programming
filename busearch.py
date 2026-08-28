import array
n=int(input())#1,2,3,4,5,6,7
a=array.array('i')
for i in range(n):
    val=int(input())
    a.append(val)
t=int(input("enter target value:"))#4
left=0
right=n-1
result=-1
while left<=right:
    mid=(left+right)//2
    if a[mid]==t:
        result=mid
        break
    elif a[mid]<t:
        left=mid+1
    elif a[mid]>t:
         right=mid-1
if result!=-1:
    print("element found at index",result)
else:
    print("element not found")