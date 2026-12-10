"""Conversión y presentación de números sin depender de locale."""

import re
from decimal import ROUND_HALF_UP, Decimal


def interpretar_numero(valor, origen="ES"):
    """Devuelve Decimal; valida separadores según ES o US."""
    if origen not in ("ES", "US"):
        raise ValueError("Origen debe ser ES o US")
    if isinstance(valor, bool):
        raise ValueError("No se admite un booleano")  # noqa: TRY004
    if isinstance(valor, (int, float, Decimal)):
        resultado = Decimal(str(valor))
    else:
        texto = str(valor).strip()
        miles, decimal = (".", ",") if origen == "ES" else (",", ".")
        m, d = re.escape(miles), re.escape(decimal)
        if not re.fullmatch(
            rf"[+-]?(?:[0-9]+|[0-9]{{1,3}}(?:{m}[0-9]{{3}})+)(?:{d}[0-9]+)?", texto
        ):
            raise ValueError(f"Número inválido: {valor!r}")
        resultado = Decimal(texto.replace(miles, "").replace(decimal, "."))
    if not resultado.is_finite():
        raise ValueError("Número no finito")
    return resultado


def redondear(valor, decimales=2, origen="ES"):
    if not isinstance(decimales, int) or decimales < 0:
        raise ValueError("Decimales debe ser un entero no negativo")
    return interpretar_numero(valor, origen).quantize(
        Decimal(1).scaleb(-decimales), rounding=ROUND_HALF_UP
    )


def numero_es(valor, decimales=2, origen="ES"):
    return format(redondear(valor, decimales, origen), f",.{decimales}f").translate(
        str.maketrans(",.", ".,")
    )


def porcentaje_es(valor, decimales=2, origen="ES", proporcion=False):
    n = interpretar_numero(valor, origen)
    return numero_es(n * 100 if proporcion else n, decimales) + " %"


def variacion_porcentual(anterior, actual, origen="ES"):
    a, b = (interpretar_numero(x, origen) for x in (anterior, actual))
    if a == 0:
        raise ValueError("El valor inicial no puede ser cero")
    return (b - a) / a * 100
