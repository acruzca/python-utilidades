import unittest
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from python_utilidades import csv_utils as cu
from python_utilidades import excel_utils as eu
from python_utilidades import fechas_es as fe
from python_utilidades import graficos_utils as gu
from python_utilidades import monedas_es as me
from python_utilidades import numeros_es as ne
from python_utilidades import pandas_utils as pu
from python_utilidades import textos_es as te


class UtilidadesTest(unittest.TestCase):
    def test_fechas(self):
        self.assertEqual(fe.fecha_es("2026-01-25"), "25/01/2026")
        self.assertEqual(fe.fecha_es("01/25/2026", origen="US"), "25/01/2026")

    def test_numeros(self):
        self.assertEqual(ne.numero_es("1,234.56", origen="US"), "1.234,56")
        with self.assertRaises(ValueError):
            ne.interpretar_numero("12.34")

    def test_monedas(self):
        self.assertEqual(me.total_con_iva(100), Decimal("121.00"))
        self.assertEqual(me.base_sin_iva(121), Decimal("100.00"))

    def test_textos(self):
        self.assertEqual(te.quitar_tildes("España, café"), "España, cafe")

    def test_pandas(self):
        df = pd.DataFrame({"Importe": ["1,50", "error"]})
        r = pu.convertir_numeros(df, "Importe", errores="coerce")
        self.assertEqual(r.iloc[0, 0], 1.5)
        self.assertTrue(pd.isna(r.iloc[1, 0]))
        self.assertEqual(df.iloc[0, 0], "1,50")

    def test_archivos(self):
        df = pd.DataFrame({"Importe": [1.5, 2.5]})
        with TemporaryDirectory() as d:
            p = Path(d)
            cu.guardar_csv(df, p / "a.csv")
            pd.testing.assert_frame_equal(df, cu.leer_csv(p / "a.csv"))
            eu.guardar_excel(df, p / "a.xlsx")
            pd.testing.assert_frame_equal(df, eu.leer_excel(p / "a.xlsx"))
            fig, ax = gu.histograma(df, "Importe")
            gu.guardar_grafico(fig, p / "a.png")
            self.assertTrue((p / "a.png").stat().st_size > 0)
            plt.close(fig)
