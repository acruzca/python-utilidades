# Python Utilidades

Biblioteca de funciones reutilizables para trabajar con datos en español (España), especialmente en análisis de datos, IA y Big Data. Versión inicial 0.2.0.

## Instalación en Windows (PowerShell)

Recomendado: Python 3.11 o superior. Activa el entorno virtual del proyecto consumidor e instala desde la ruta de la biblioteca:

```powershell
python -m pip install "C:\ruta\python-utilidades"
```

Para desarrollar la biblioteca y reflejar cambios sin reinstalar:

```powershell
python -m pip install -e "C:\ruta\python-utilidades"
```

Desde la raíz de la biblioteca, usa `python -m pip install -e .` y ejecuta `python ejemplos/ejemplos.py` y `python -m unittest discover -s tests -v`. Las dependencias se instalan automáticamente. En Jupyter selecciona el kernel del entorno donde instalaste la biblioteca. No está publicada en PyPI.

Para desinstalar: `python -m pip uninstall python-utilidades`.

## Referencia rápida

### fechas_es.py

```python
from python_utilidades import fechas_es as fe
print(fe.fecha_es('2026-01-25'))  # 25/01/2026
print(fe.fecha_es('01/25/2026', origen='US'))
print(fe.fecha_larga('2026-01-25', incluir_dia=True))
```

Funciones: `interpretar_fecha`, `fecha_es`, `fecha_hora_es`, `hora_es`, `nombre_mes`, `nombre_dia`, `fecha_larga`, `fecha_iso`, `ahora_madrid`, `convertir_zona`, `sumar_dias`, `diferencia_dias`, `convertir_columna`. Las fechas con barras se interpretan como españolas salvo `origen='US'`. Conserva datetime para calcular y ordenar. Para zonas horarias en Windows se incluye tzdata.

### numeros_es.py

```python
from python_utilidades import numeros_es as ne
print(ne.numero_es('1,234.56', origen='US'))  # 1.234,56
print(ne.porcentaje_es(0.125, proporcion=True))  # 12,50 %
```

| Función | Resultado |
|---|---|
| interpretar_numero(valor, origen='ES') | Decimal validado |
| redondear(valor, decimales=2, origen='ES') | Decimal redondeado HALF_UP |
| numero_es(valor, decimales=2, origen='ES') | Texto con miles y coma decimal |
| porcentaje_es(valor, decimales=2, origen='ES', proporcion=False) | Texto porcentual |
| variacion_porcentual(anterior, actual, origen='ES') | Variación porcentual relativa al valor inicial |

### monedas_es.py

```python
from python_utilidades import monedas_es as me
print(me.moneda_es(me.total_con_iva(100, 21)))  # 121,00 €
```

Funciones: `interpretar_importe(valor, origen='ES', moneda='EUR')`, `moneda_es(valor, moneda='EUR', origen='ES', decimales=2)`, `calcular_iva(base, tipo=21, origen='ES')`, `total_con_iva`, `base_sin_iva(total, tipo=21, origen='ES')`, `aplicar_descuento(importe, porcentaje, origen='ES')`, `convertir_moneda(importe, tipo_cambio, origen='ES')`. Los cálculos devuelven Decimal. El tipo de IVA y el cambio deben proporcionarse según el caso; no se consultan cotizaciones ni se determina el tratamiento fiscal. El redondeo monetario es a dos decimales.

### textos_es.py

```python
from python_utilidades import textos_es as te
print(te.nombre_columna('Fecha de creación'))  # fecha_de_creacion
print(te.quitar_tildes('España, café'))  # España, cafe
```

Funciones: `limpiar_espacios(texto)`, `quitar_tildes(texto, conservar_enie=True)`, `normalizar_texto(texto, sin_tildes=False, minusculas=True)`, `nombre_columna(texto)`, `contar_palabras(texto)`, `slug(texto)`.

### csv_utils.py

```python
from python_utilidades import csv_utils as cu
df = cu.leer_csv_us('datos.csv')
cu.guardar_csv(df, 'datos_es.csv')
```

Funciones: `leer_csv`, `guardar_csv`, `leer_csv_us`, `convertir_csv_a_es(origen, destino, **opciones)`. Por defecto CSV español usa punto y coma, coma decimal y UTF-8 con BOM. El CSV estadounidense usa coma y punto decimal. Puedes pasar opciones de Pandas como `dtype` para preservar códigos con ceros iniciales. La conversión no detecta automáticamente fechas ni convierte columnas de texto monetario.

### excel_utils.py

```python
from python_utilidades import excel_utils as eu
eu.guardar_varias_hojas({'Datos': df, 'Muestra': df.head()}, 'informe.xlsx')
print(eu.listar_hojas('informe.xlsx'))
```

Funciones: `leer_excel(ruta, hoja=0, **opciones)`, `listar_hojas(ruta)`, `guardar_excel(df, ruta, hoja='Datos', indice=False)`, `guardar_varias_hojas(hojas, ruta, indice=False)`. Solo XLSX; las fechas se mantienen como fechas Excel. La escritura reemplaza el archivo de destino. Excel no admite datetime con zona horaria: conviértelo a la zona deseada y elimina la información de zona antes de exportar.

### pandas_utils.py

```python
from python_utilidades import pandas_utils as pu
print(pu.resumen_dataset(df))
df = pu.normalizar_columnas(df)
```

Funciones: `resumen_dataset(df)`, `normalizar_columnas(df)`, `eliminar_duplicados(df, columnas=None)`, `limpiar_textos(df, columnas)`, `convertir_numeros(df, columna, origen='ES', errores='raise')`, `estadisticas(df, columna)`, `correlaciones(df, metodo='pearson')`. Las transformaciones devuelven copias. `errores='coerce'` convierte entradas inválidas a NaN. La conversión numérica devuelve floats para análisis estadístico, no para contabilidad exacta.

### graficos_utils.py

```python
from python_utilidades import graficos_utils as gu
import matplotlib.pyplot as plt
fig, ax = gu.grafico_lineas(df, 'Fecha', 'Ventas')
gu.guardar_grafico(fig, 'ventas.png')
plt.show()
```

Funciones: `grafico_lineas(df, x, y, titulo='Evolución')`, `grafico_barras`, `histograma(df, columna, intervalos=10, titulo='Distribución')`, `grafico_dispersion`, `guardar_grafico(fig, ruta, dpi=150)`. Devuelven Figure y Axes para personalización; las fechas del gráfico de líneas deben ser datetime. Cierra las figuras cuando no las necesites.

## Ejemplo integral

Consulta `ejemplos.py`: crea un dataset de ventas, muestra un diagnóstico y exporta CSV, XLSX y PNG a `salidas/`.

## Criterios de uso

- Mantén números y fechas en tipos nativos para análisis; aplica el formato español al presentar resultados.
- Indica explícitamente ES o US para evitar ambigüedades como `01/02/2026` o `1.234`.
- No sobrescribas datos originales sin copia. Las funciones de exportación reemplazan archivos existentes.
- Si exportas datos de terceros a Excel, revisa cadenas que puedan interpretarse como fórmulas; no se incluye sanitización automática.
- Las pruebas incluidas son básicas y no cubren todos los formatos, zonas horarias ni casos extremos.
- No se ha asignado una licencia de distribución: decide cuál utilizar antes de publicar el repositorio.
