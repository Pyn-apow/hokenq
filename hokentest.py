TF=[True,False,False,True,True,True,True,True,True,True,
      True,False,False,False,False,False,True,False,True,True,
      False,False,False,True,True,True,False,True,False,True,
      False,True,True,True,False,True,True,True,False,False,
      True,True,False,True,False,False,True,True,False,False,
      True,True,True,True,False,False,False,True,True,False,
      True,False,False,False,True,True,False,True,False,False,
      False,False,True,False,True,False,False,False,False,True,
      True,False,True,False,True,True,True,True,False,False]

for i in range(6):
    s=""
    for j in range(5):
        s += str(TF[3*(5*i+j)]*4 + TF[3*(5*i+j)+1]*2 + TF[3*(5*i+j)+2])
    print(s)