
print("donner n:")
n=int(input("n"))

S=0
F=1
for i in range(1,n+1):
    S=S+i
    F=F*i
print("la somme est :", S)
print("le fact est :",F)

