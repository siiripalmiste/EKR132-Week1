#kirjutada programm, mis küsib kasutajalt nime ja tervitab teda nimepidi.

#Algus
#küsi kasutajalt eesnimi
#Salvesta väärtus muutujasse first_name
#väljastab tervitust: "Hello, eesnimi!"
#LÕPP


first_name = input("enter your first name:")
#print("Hello, " + first_name + "!")

#f-string
print(f"Hello, {first_name}!")
#tehke nii, et programm küsib mitte ainult eesnime, vaid ka perekonnanime ning tervitaks teda nime ja perekonnanimega.
last_name = input("enter yor last name:")
print(f"Hello, {first_name + " " + last_name}!")
