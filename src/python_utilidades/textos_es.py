"""Normalización Unicode y limpieza de cadenas."""

import re
import unicodedata


def limpiar_espacios(texto):
    return " ".join(texto.split())


def quitar_tildes(texto, conservar_enie=True):
    resultado = []
    for c in unicodedata.normalize("NFC", texto):
        if conservar_enie and c in "ñÑ":
            resultado.append(c)
        else:
            resultado.extend(
                x
                for x in unicodedata.normalize("NFD", c)
                if not unicodedata.combining(x)
            )
    return "".join(resultado)


def normalizar_texto(texto, sin_tildes=False, minusculas=True):
    texto = limpiar_espacios(unicodedata.normalize("NFC", texto))
    if sin_tildes:
        texto = quitar_tildes(texto)
    return texto.lower() if minusculas else texto


def nombre_columna(texto):
    return re.sub(r"[^a-z0-9]+", "_", quitar_tildes(str(texto), False).lower()).strip(
        "_"
    )


def contar_palabras(texto):
    return len(re.findall(r"\b[^\W_]+\b", texto))


def slug(texto):
    return nombre_columna(texto).replace("_", "-")
