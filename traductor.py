# Traducir del Español al ingles

from translate import Translator

traductor = Translator(from_lang="spanish", to_lang="english")

texto = input("¿Que quieres traducir?: ")
respuesta = traductor.translate(texto)
print(respuesta)