def transpose(l):
    new_list=[]
    for i in range(len(l)+1):
       new_list.append([l[0][i],l[1][i]])
    l=new_list
    print(l)
l=[[1,2,3],[4,5,6]]
transpose(l)