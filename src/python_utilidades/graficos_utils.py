"""Gráficos Matplotlib con etiquetas en español; devuelve Figure y Axes."""

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from .numeros_es import numero_es


def _preparar(titulo, etiqueta_x, etiqueta_y):
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.set(title=titulo, xlabel=etiqueta_x, ylabel=etiqueta_y)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: numero_es(x, 2)))
    return fig, ax


def grafico_lineas(df, x, y, titulo="Evolución"):
    fig, ax = _preparar(titulo, x, y)
    ax.plot(df[x], df[y])
    fig.autofmt_xdate() if str(df[x].dtype).startswith("datetime") else None
    if str(df[x].dtype).startswith("datetime"):
        from matplotlib.dates import DateFormatter

        ax.xaxis.set_major_formatter(DateFormatter("%d/%m/%Y"))
    fig.tight_layout()
    return fig, ax


def grafico_barras(df, x, y, titulo="Comparación"):
    fig, ax = _preparar(titulo, x, y)
    ax.bar(df[x], df[y])
    fig.tight_layout()
    return fig, ax


def histograma(df, columna, intervalos=10, titulo="Distribución"):
    fig, ax = _preparar(titulo, columna, "Frecuencia")
    ax.hist(df[columna].dropna(), bins=intervalos)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: numero_es(x, 2)))
    fig.tight_layout()
    return fig, ax


def grafico_dispersion(df, x, y, titulo="Relación entre variables"):
    fig, ax = _preparar(titulo, x, y)
    ax.scatter(df[x], df[y])
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: numero_es(x, 2)))
    fig.tight_layout()
    return fig, ax


def guardar_grafico(fig, ruta, dpi=150):
    fig.savefig(ruta, dpi=dpi, bbox_inches="tight")
