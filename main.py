test_dict={'codingal':2,'is':3,'best':4}
print("the original dictionary is:",test_dict)
k= 2
res = 0
for key in test_dict:
    if test_dict[key]==k:
     res=res+1
    print("the frequency of k is:"+str(res))
