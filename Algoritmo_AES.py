#Programa para cifrar mensajes con el metodo AES, mediante el uso de librerias.

# Importamos la clase AES desde el modulo Crypto.Cipher (para crear los objetos de cifrado)
# Importamos "get_random_bytes" de "Crypto.Random" para generar la clave secreta (bits aleatorios)
# Imporatmos "base64" para convertir datos binarios en letras y numeros legibles (binario (hexadecimal) --> texto (caracteres))
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64

# 1. Generar clave de 128 bits de forma aleatoria ---
key = get_random_bytes(16)

# 2. Crear objeto AES en modo EAX ---
# (cipher es la variable. La "Maquina" lista para funcionar. Como parametros le dimos la Key, y le asignamos un "modo de operación",
# en este caso "EAX" para cifrado de mensajes, y generacion de un tag de autentificacion)
cipher = AES.new(key, AES.MODE_EAX)

# 3. Cifrar mensaje ---
mensaje = "Hola desde la universidad de la costa"

# nonce es "number used once" se refiere a que es un número unico que se genera cuando se crea un objeto AES.
# Por eso podemos acceder a el con "cipher.nonce" cipher es el objeto AES.
# Su funcion principal es la de garantizar que aunque cifres el mismo mensaje con la misma clave, el resultado sea diferente cada vez.
nonce = cipher.nonce

# Con la funcion de desempaquetado de Python recibimos en orden los dos resultados que en este caso nos entrega la funcion.
# "mensaje.encode()" convierte el texto plano en bytes, para que AES trabaje con ellos.
# "encrypt_and_digest()" Es una funcion que hace dos cosas. Cifra el mensaje, produciendo un texto ilegible (ciphertext). Y genera un tag de autentificacion, que sirve para verificar que el mensaje no fue alterado.
ciphertext, tag = cipher.encrypt_and_digest(mensaje.encode())



# Del objeto base64 usamos el metodo "b64encode()" que nos permite pasar de Hexadecimal a caracteres reconocibles.
# Sin embargo, todavia esta en formato b'' byte. Usamos ".decode()" para pasarlos a texto plano. He imprimimos.
# Guardamos el codigo en una variable para mostrarla despues.
mensaje_cifrado = base64.b64encode(ciphertext).decode()

print("-----")
print("Texto cifrado (base64):", mensaje_cifrado)
print("")
print("Texto cifrado en Hexadecimal:", ciphertext)
print("")

# 4. Descifrar mensaje ---

# Creamos un nuevo objeto AES para descifrar. Le pasamos los mismo parametros de modo "EAX", y de key. Incluimos el parametro "nonce" y le pasamos el valor de nonce que guardamos antes.
# Despues usamos el metodo ".descrypt()" sobre el nuevo objeto AES, y le pasamos la variable que contiene el mensaje cifrado. Junto con esto usamos ".decode()" para pasarlo a texto plano e imprimir más tarde.
cipher_descifrado = AES.new(key, AES.MODE_EAX, nonce=nonce)
texto_original = cipher_descifrado.decrypt(ciphertext).decode()

# Imprimimos el texto original recuperado.
print("Texto original:", texto_original)
print("-----")