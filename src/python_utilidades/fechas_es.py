"""Utilidades de fechas y horas en español. Python 3.9+.
No requiere dependencias externas salvo Pandas para convertir_columna.
Las fechas con barras se interpretan como españolas por defecto.
"""

from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

MESES = (
    "enero",
    "febrero",
    "marzo",
    "abril",
    "mayo",
    "junio",
    "julio",
    "agosto",
    "septiembre",
    "octubre",
    "noviembre",
    "diciembre",
)
DIAS = ("lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo")


def interpretar_fecha(valor, origen="ES", formato=None):
    """Devuelve datetime. origen='US' interpreta MM/DD/YYYY."""
    if origen not in ("ES", "US"):
        raise ValueError("El origen debe ser ES o US")
    if isinstance(valor, datetime):
        return valor
    if isinstance(valor, date):
        return datetime.combine(valor, time.min)
    texto = str(valor).strip()
    if formato:
        return datetime.strptime(texto, formato)
    try:
        return datetime.fromisoformat(texto.replace("Z", "+00:00"))
    except ValueError:
        pass
    base = "%d/%m/%Y" if origen == "ES" else "%m/%d/%Y"
    for sufijo in ("", " %H:%M", " %H:%M:%S", " %I:%M %p", " %I:%M:%S %p"):
        try:
            return datetime.strptime(texto, base + sufijo)
        except ValueError:
            pass
    raise ValueError(f"Fecha no reconocida: {valor!r}")


def fecha_es(valor, origen="ES", formato=None):
    return interpretar_fecha(valor, origen, formato).strftime("%d/%m/%Y")


def fecha_hora_es(valor, origen="ES", segundos=True, formato=None):
    patron = "%d/%m/%Y %H:%M:%S" if segundos else "%d/%m/%Y %H:%M"
    return interpretar_fecha(valor, origen, formato).strftime(patron)


def hora_es(valor, segundos=False):
    if isinstance(valor, (datetime, time)):
        hora = valor
    else:
        texto = str(valor).strip().upper()
        for patron in ("%H:%M:%S", "%H:%M", "%I:%M:%S %p", "%I:%M %p"):
            try:
                hora = datetime.strptime(texto, patron)
                break
            except ValueError:
                pass
        else:
            raise ValueError(f"Hora no reconocida: {valor!r}")
    return hora.strftime("%H:%M:%S" if segundos else "%H:%M")


def nombre_mes(valor, origen="ES"):
    return MESES[interpretar_fecha(valor, origen).month - 1]


def nombre_dia(valor, origen="ES"):
    return DIAS[interpretar_fecha(valor, origen).weekday()]


def fecha_larga(valor, origen="ES", incluir_dia=False):
    f = interpretar_fecha(valor, origen)
    texto = f"{f.day} de {MESES[f.month - 1]} de {f.year}"
    return f"{DIAS[f.weekday()].capitalize()}, {texto}" if incluir_dia else texto


def fecha_iso(valor, origen="ES"):
    return interpretar_fecha(valor, origen).date().isoformat()


def ahora_madrid():
    """En Windows puede requerir: pip install tzdata."""
    return datetime.now(ZoneInfo("Europe/Madrid"))


def convertir_zona(valor, zona_origen="UTC", zona_destino="Europe/Madrid"):
    f = interpretar_fecha(valor)
    if f.tzinfo is None:
        f = f.replace(tzinfo=ZoneInfo(zona_origen))
    return f.astimezone(ZoneInfo(zona_destino))


def sumar_dias(valor, dias, origen="ES"):
    return interpretar_fecha(valor, origen) + timedelta(days=dias)


def diferencia_dias(inicio, fin, origen="ES"):
    return (
        interpretar_fecha(fin, origen).date() - interpretar_fecha(inicio, origen).date()
    ).days


def convertir_columna(df, columna, origen="ES", formato=None, errores="raise"):
    """Devuelve copia con columna datetime; errores='coerce' produce NaT."""
    import pandas as pd

    if errores not in ("raise", "coerce"):
        raise ValueError("errores debe ser raise o coerce")

    def convertir(v):
        if pd.isna(v):
            return pd.NaT
        try:
            return interpretar_fecha(v, origen, formato)
        except (ValueError, TypeError):
            if errores == "coerce":
                return pd.NaT
            raise

    resultado = df.copy()
    resultado[columna] = pd.to_datetime(resultado[columna].map(convertir))
    return resultado
