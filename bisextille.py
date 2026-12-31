print("donner l'annee")
annee=int(input("annee :"))

if annee % 400 == 0:
   print("bisextille")
elif annee % 100 == 0:
   print("non bisextille")
elif annee % 2 == 0:
   print("bisextille")
else : 
   print("non bisextille")