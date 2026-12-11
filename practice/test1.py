# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end="  ")
#     print("")

# li=[1,0,3,4,0,5]
# re=[]
# c=0
# for i in li:
#     if i !=0:
#         re.append(i)
#     else:
#         c+=1
# for j in range(c):
#     re.append(0)
# print(re)

# li=[1,2,4,5,6]
# for i in range(1,len(li)+2):
#     if i not in li:
#         print(i)
#         break

# n=9
# for i in range(n,0,-1):
#     print(" "*i,end="")
#     for j in range(1,n-i+2):
#         if i<n:
#             print(j,end=" ")
#         else:
#             print(" ",end="")
#     print("1")

li=[1,2,2,3,3,3,4,5,5,5]
di={}
for i in li:
    if i in di:
        di[i]+=1
    else:
        di[i]=1
print(di)