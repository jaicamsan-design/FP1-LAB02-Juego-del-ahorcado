import random

def elige_palabra(fichero="palabras.txt"):
    """
    Devuelve una palabra aleatoria tomada de un fichero de texto.

    Parámetros:
        fichero: ruta al archivo que contiene las palabras (una por línea).

    Devuelve:
        Una palabra (str) elegida al azar del fichero.
    """
    with open(fichero, "r", encoding="utf-8") as f:
        lineas = f.readlines()
    # Quitar saltos de línea y espacios
    palabras = [linea.strip() for linea in lineas if linea.strip() != ""]
    return random.choice(palabras)

def normalizar(cadena):
    """
    Normaliza una cadena de texto realizando las siguientes operaciones:
        - convierte a minúsculas
        - quita espacios en blanco al principio y al final
        - elimina acentos y diéresis        
    
    Parámetros:
      cadena: cadena de texto que hay que sanear
    
    Devuelve:
      Cadena de texto con la palabra normalizada
    """
    resultado = cadena.lower().strip()

    tabla = str.maketrans("áéíóúäëïöü", "aeiouaeiou")
    resultado = resultado.translate(tabla)

    return resultado

def enmascarar(palabra_secreta, letras_usadas=""):
    '''Devuelve una cadena de texto con la palabra enmascarada. 
    Las letras que no están en letras_usadas se muestran como guiones bajos (_).

    Parámetros:
    - palabra_secreta: cadena de texto con la palabra que se debe enmascarar
    - letras_usadas: cadena de texto con las letras que se deben mostrar (por defecto cadena vacía)

    Devuelve:
      Cadena de texto con la palabra enmascarada
    '''
    resultado = ""

    for letra in palabra_secreta:
        if letra in letras_usadas:
            resultado += letra

        else:
            resultado += "_"
    return resultado

def ha_ganado(palabra_enmascarada):
    '''Devuelve True si el jugador ha ganado (es decir, si no quedan letras por descubrir en la palabra enmascarada).

    Parámetros:
    - palabra_enmascarada: cadena de texto con la palabra enmascarada 

    Devuelve:
    - True si el jugador ha ganado, False en caso contrario
    '''
    if palabra_enmascarada.isalpha():
        return True
    else:
        return False

def mostrar_estado(palabra_enmascarada: str, letras_usadas:str, intentos_restantes: int):
    estado = " ".join(palabra_enmascarada)
    print(f"""Estado: {estado}
Letras usadas: {letras_usadas}
Intentos restantes: {intentos_restantes}""")

def pedir_letra(letras_ya_solicitadas: str):
    while True:
        letra = input("Introduce una letra:").lower()
        
        if len(letra) != 1:
            print("Debes introducir una letra")
            letra = input("Introduce una letra:")

        if letra.lower() in letras_ya_solicitadas.lower():
            print("Esa letra ya la has usado anteriormente")
            letra = input("Introduce una letra:")

        return letra.lower()

def jugar(palabra_secret: str, max_intentos: int = 6):
    palabra = normalizar(palabra_secret)
    
    if len(palabra) == 0:
        return None

    palabra_guiones = enmascarar(palabra, letras_used)
    num_intentos = max_intentos
    letras_used = ""

    while num_intentos != 0 and ha_ganado(palabra_guiones) == False:
        print(f"Estado del juego: {mostrar_estado(palabra_guiones, letras_used, num_intentos)}")
        nueva_letra = pedir_letra(letras_used)
        print(f"Dime una nueva letra: {nueva_letra}")
        letras_used += nueva_letra

        if nueva_letra not in palabra_secret:
            print("Esta letra no pertenece a la solución")
            num_intentos -= 1

        else:
            print("Esta letra SÍ pertenece a la solución")
            palabra_guiones = enmascarar(palabra_secret, num_intentos)

    if ha_ganado(palabra_guiones) == True:
        print("HAS GANADO")

    else:
        print("HAS PERDIDO")
    
    return f"Esta es la palabra original: {palabra_secret}"