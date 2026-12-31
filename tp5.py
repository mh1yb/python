import random

S=random.randint(1, 20)

N=0
while S!=N :
  N=int(input("n"))
  if N<S :
    print("trop,petit")

  elif N>S :
    print("trop,grand")

  else:
     print("bravo")