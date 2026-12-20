### sets in python represent in {}
### sets does not allowed duplicate value.
# a={"ram ",10,20}
# print(a)
# set.add(67)

# a={"ram ",[2,4,5]}
# print(a)
# it not allowed mutable data type 

# a={10,90.5,75}
# print(a)
# sets in python are unorder ....

### create a  empty sets
# a= set()
# print(type(a))

## if we use{} this create a empty dictionary 
## build in function in sets..

# set={10,"ram ","karan","60" }
# # print(set)

# set.update([40,"riya"])
# print(set)

# set.pop()
# print(set)
# set.clear()
# print(set)

# a={10,50,"ram",90}
# b={50,"ram",66,50,40}
# c=a.union(b)
# print(c)
# print(a.intersection(b))

"""summary  build in fnction are add()\n,update( add mu;tiple elements ),\npop ( remove any element),according to my practice delete not exist,copy,union ,clear , intersection"""


### practice set 

# ques1 enter a word in dictionary from user

# dic1={
#     "namesta":"hello",
#     "chapad":"slap",
#     "hasna":"laugh"
# }

# r=input("enter the word  you want meaning:")
# print(dic1[r])

# dic={
#     "ram":"20",
# }
# print(dic.update({"ram":90}))
# ques 2
## enter 8 no from user and show only non duplicate no ..
# s1=set()
# a1=int(input ("enter the first no :"))
# s1.add(a1)

# a2=int(input ("enter the 2 no :"))
# s1.add(a2)
# a3=int(input ("enter the 3 no :"))
# s1.add(a3)
# a4=int(input ("enter the 4 no :"))
# s1.add(a4)
# a5=int(input ("enter the 5no :"))
# s1.add(a5)
# a6=int(input ("enter the 6 no :"))
# s1.add(a6)
# print(s1)
# ques 3
# s1={18,"18"}
# # print(s1)
# s1=set()
# s1.add(20)
# s1.add(20.0)
# s1.add("20")
# print(len(s1))

## ques4 create dictionary enter the value
# s= {}
# s1=input("enter the name:")
# s2= input("enter the language:")
# s.update({s1:s2})
# s1=input("enter the name:")
# s2= input("enter the language:")
# s.update({s1:s2})
# s1=input("enter the name:")
# s2= input("enter the language:")
# s.update({s1:s2})
# print(s)

### if keys are same to update value is taken if values are same so no effect .