"""CSV con Pandas; valores predeterminados adecuados para Excel español."""

import pandas as pd


def leer_csv(ruta, separador=";", decimal=",", codificacion="utf-8-sig", **opciones):
    return pd.read_csv(
        ruta, sep=separador, decimal=decimal, encoding=codificacion, **opciones
    )


def guardar_csv(
    df,
    ruta,
    separador=";",
    decimal=",",
    codificacion="utf-8-sig",
    indice=False,
    **opciones,
):
    df.to_csv(
        ruta,
        sep=separador,
        decimal=decimal,
        encoding=codificacion,
        index=indice,
        **opciones,
    )


def leer_csv_us(ruta, **opciones):
    return leer_csv(ruta, separador=",", decimal=".", **opciones)


def convertir_csv_a_es(origen, destino, **opciones):
    df = leer_csv_us(origen, **opciones)
    guardar_csv(df, destino)
    return df
