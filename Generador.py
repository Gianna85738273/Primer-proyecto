import random

caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

cantidad_c = int(input("Cuantos caracteres quieres que contenga tu contraseña?"))

contrasena = ""

for i in range(cantidad_c):
    contrasena += random.choice(caracteres)
print(contrasena)
