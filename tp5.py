import random

s=random.randint(1, 20)

n=0
while s!=n :
  n=int(input("n"))
  if n<s :
    print("trop,petit")

  elif n>s :
    print("trop,grand")

  else:
     print("bravo")
