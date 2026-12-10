"""Importes monetarios con Decimal; no consulta tipos de cambio."""

from .numeros_es import interpretar_numero, numero_es, redondear


def interpretar_importe(valor, origen="ES", moneda="EUR"):
    simbolos = {"EUR": "€", "USD": "$", "GBP": "£"}
    if isinstance(valor, str):
        valor = valor.strip()
        for marca in (moneda, simbolos.get(moneda, moneda)):
            valor = valor.removeprefix(marca).removesuffix(marca).strip()
    return interpretar_numero(valor, origen)


def moneda_es(valor, moneda="EUR", origen="ES", decimales=2):
    simbolo = {"EUR": "€", "USD": "$", "GBP": "£"}.get(moneda, moneda)
    return (
        f"{numero_es(interpretar_importe(valor, origen, moneda), decimales)} {simbolo}"
    )


def calcular_iva(base, tipo=21, origen="ES"):
    base, tipo = interpretar_numero(base, origen), interpretar_numero(tipo, origen)
    if tipo < 0:
        raise ValueError("IVA negativo")
    return redondear(base * tipo / 100)


def total_con_iva(base, tipo=21, origen="ES"):
    base = redondear(base, origen=origen)
    return base + calcular_iva(base, tipo, origen)


def base_sin_iva(total, tipo=21, origen="ES"):
    total, tipo = interpretar_numero(total, origen), interpretar_numero(tipo, origen)
    if tipo < 0:
        raise ValueError("IVA negativo")
    return redondear(total / (1 + tipo / 100))


def aplicar_descuento(importe, porcentaje, origen="ES"):
    importe, porcentaje = (
        interpretar_numero(importe, origen),
        interpretar_numero(porcentaje, origen),
    )
    if not 0 <= porcentaje <= 100:
        raise ValueError("Descuento fuera de rango")
    return redondear(importe * (1 - porcentaje / 100))


def convertir_moneda(importe, tipo_cambio, origen="ES"):
    tasa = interpretar_numero(tipo_cambio, origen)
    if tasa <= 0:
        raise ValueError("Tipo de cambio debe ser positivo")
    return redondear(interpretar_numero(importe, origen) * tasa)
