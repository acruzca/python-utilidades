"""Importación y exportación XLSX mediante Pandas y openpyxl."""

import pandas as pd


def leer_excel(ruta, hoja=0, **opciones):
    return pd.read_excel(ruta, sheet_name=hoja, engine="openpyxl", **opciones)


def listar_hojas(ruta):
    with pd.ExcelFile(ruta, engine="openpyxl") as libro:
        return libro.sheet_names


def guardar_excel(df, ruta, hoja="Datos", indice=False):
    guardar_varias_hojas({hoja: df}, ruta, indice)


def guardar_varias_hojas(hojas, ruta, indice=False):
    if not hojas:
        raise ValueError("Se requiere al menos una hoja")
    with pd.ExcelWriter(
        ruta,
        engine="openpyxl",
        date_format="DD/MM/YYYY",
        datetime_format="DD/MM/YYYY HH:MM:SS",
    ) as escritor:
        for nombre, df in hojas.items():
            df.to_excel(escritor, sheet_name=nombre, index=indice)
            ws = escritor.sheets[nombre]
            ws.freeze_panes = "A2"
            ws.auto_filter.ref = ws.dimensions
            from datetime import date, datetime

            for fila in ws.iter_rows():
                for celda in fila:
                    if isinstance(celda.value, datetime):
                        celda.number_format = "dd/mm/yyyy hh:mm:ss"
                    elif isinstance(celda.value, date):
                        celda.number_format = "dd/mm/yyyy"
