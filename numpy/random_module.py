import numpy as np
'''a=np.random.rand()
print(a)'''

'''a=np.random.rand(5)
print(a)'''

'''a=np.random.randint(1,10, size=(3,3))
print(a)'''

'''a=np.random.choice([40,30,50])
print(a)'''

'''a=["A","B","C"]
b=a[1]
d=a[2]
c=np.random.randint(1000,9999)
E=str(c)
print(d+E+b)'''

a=list("ABCDEFGHIJKLMNOPQRSTUVWXYZ012345678910") 
b="".join(np.random.choice(a,4))
print(b)

