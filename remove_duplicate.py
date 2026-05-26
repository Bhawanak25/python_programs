def remdup(l):
    k=[]
    for i in l:
        if(i not in k):
            k.append(i)
        else:
            continue
    l=k
    print(l)
l=[1,2,3,4,1,2,3,9]
remdup(l)