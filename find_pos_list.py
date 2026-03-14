lst=[1,2,4,5,6,67,8]
pos=-1
found=False
v=int(input("enter elemnet:"))
for i in range (0,len(lst)):
    if(lst[i]==v):
        pos=i
        found=True
if(pos==-1):
    found=False
print("element found at position : ",pos)