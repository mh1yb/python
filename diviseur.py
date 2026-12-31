print("donner n")
n=int(input("n = "))

c=0
for i in range(1,n+1):
   if n % i == 0 :
    print(i)
    c=c+1
if c==2:
  print("Le nombre est premier")
else:
  print("Le nombre n'est pas premier")