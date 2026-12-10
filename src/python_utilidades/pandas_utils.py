"""Operaciones de diagnóstico y limpieza sin modificar el DataFrame original."""

import pandas as pd

from .numeros_es import interpretar_numero
from .textos_es import nombre_columna


def resumen_dataset(df):
    return pd.DataFrame(
        {
            "tipo": df.dtypes.astype(str),
            "nulos": df.isna().sum(),
            "porcentaje_nulos": df.isna().mean() * 100,
            "unicos": df.nunique(),
        }
    )


def normalizar_columnas(df):
    nombres = [nombre_columna(c) for c in df.columns]
    if len(set(nombres)) != len(nombres) or "" in nombres:
        raise ValueError("La normalización produce nombres duplicados o vacíos")
    resultado = df.copy()
    resultado.columns = nombres
    return resultado


def eliminar_duplicados(df, columnas=None):
    return df.drop_duplicates(subset=columnas).copy()


def limpiar_textos(df, columnas):
    resultado = df.copy()
    for c in columnas:
        resultado[c] = resultado[c].map(
            lambda x: " ".join(x.split()) if isinstance(x, str) else x
        )
    return resultado


def convertir_numeros(df, columna, origen="ES", errores="raise"):
    if errores not in ("raise", "coerce"):
        raise ValueError("errores debe ser raise o coerce")

    def convertir(x):
        if pd.isna(x):
            return float("nan")
        try:
            return float(interpretar_numero(x, origen))
        except (ValueError, ArithmeticError):
            if errores == "raise":
                raise
            return float("nan")

    resultado = df.copy()
    resultado[columna] = resultado[columna].map(convertir)
    return resultado


def estadisticas(df, columna):
    return df[columna].describe()


def correlaciones(df, metodo="pearson"):
    return df.select_dtypes(include="number").corr(method=metodo)
