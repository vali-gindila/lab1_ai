#a=int(input())
#b=a+5
#b=a/5
#b=a//5
#b=a*5
#b=a**5
#print(b)

#s1="python"
#print(s1[0])
#slicing=s1[0:3:1] #[ : :-1] reverse the string
#print(slicing)

#user=input("enter your name")
#password=input("enter your password")
#print("your name is {} and your password is {}".format(user, '*' * len(password)))

#l1=[1,2,3,4,5]
#a,b,*rest=l1#*rest is used to store the remaining elements of the list after unpacking the first two elements into a and b.
#print(rest)
#l1.append(6)
#print(l1)

#matrice=[[1,2,3],[4,5,6],[7,8,9]]
#for i in range(len(matrice)):
#    for j in range(len(matrice[i])):
#        print(matrice[i][j],end=' ')
#    print()

#t1=(1,3,4,2,0)#tuples are immutable
#print(t1[0])
#t1=list(t1)#converting tuple to list
#t1.append(6)
#print(t1)
#t1.sort()#sort the list
#print(t1)
#sorted_t1=sorted(t1)#returns a new sorted list without modifying the original list
#print(sorted_t1)

#s1={1,2,3,4,5}
#s2={4,5,6,7,8}
#print(s1.union(s2))#returns a new set that contains all the unique elements from both sets
#print(s1.intersection(s2))#returns a new set that contains only the elements that are present in both sets
#print(s1.difference(s2))#returns a new set that contains the elements that are present in s1 but not in s2
#print(s1.symmetric_difference(s2))#returns a new set that contains the elements that are present in either s1 or s2 but not in both sets

{"nume": "John", "varsta": 30, "oras": "New York"} #dictionaries are mutable
