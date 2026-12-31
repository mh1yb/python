import math

print(("donner la note"))
N=int(input("la note:", ))


if N>=0 and N<10:
   print("ajourne")


elif N>=10 and N<12:
   print("passable")


elif N>=12 and N<14:
  print("assez bien")


elif N>=14 and N<16:
  print("bien")


elif N>=16 and N<20:
  print("tres.bien")


else :
  print("invalid")

