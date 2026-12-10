from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from python_utilidades import fechas_es as fe
from python_utilidades import numeros_es as ne
from python_utilidades import monedas_es as me
from python_utilidades import textos_es as te
from python_utilidades import csv_utils as cu
from python_utilidades import excel_utils as eu
from python_utilidades import pandas_utils as pu
from python_utilidades import graficos_utils as gu

if __name__ == '__main__':
    print(fe.fecha_es('2026-01-01'))
    print(ne.numero_es('1,234.56', origen='US'))
    print(me.moneda_es(me.total_con_iva(100)))
    print(te.normalizar_texto('  ÁRBOL  ', sin_tildes=True))
    df = pd.DataFrame({'Fecha': pd.to_datetime(['2026-01-01', '2026-01-02']), 'Ventas': [120.5, 250.75]})
    print(pu.resumen_dataset(df))
    salida = Path('salidas')
    salida.mkdir(exist_ok=True)
    cu.guardar_csv(df, salida/'ventas.csv', date_format='%d/%m/%Y')
    eu.guardar_excel(df, salida/'ventas.xlsx')
    fig, ax = gu.grafico_lineas(df, 'Fecha', 'Ventas')
    gu.guardar_grafico(fig, salida/'ventas.png')
    plt.close(fig)
