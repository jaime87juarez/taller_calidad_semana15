"""Pruebas unitarias de las metricas de ventas."""

import pandas as pd
import pytest

from src.procesamiento import calcular_metricas_ventas


def test_calculo_ventas():
    datos = pd.DataFrame({'venta': [100, 200, 300]})
    resultado = calcular_metricas_ventas(datos)
    assert resultado['total_ventas'] == pytest.approx(600)
    assert resultado['promedio_ventas'] == pytest.approx(200)
    assert resultado['cantidad_ventas'] == 3


@pytest.mark.parametrize('datos', [pd.DataFrame(), pd.DataFrame({'venta': []})])
def test_dataframe_vacio(datos):
    assert calcular_metricas_ventas(datos) == {
        'total_ventas': 0.0, 'promedio_ventas': 0.0, 'cantidad_ventas': 0
    }


def test_columna_faltante():
    with pytest.raises(ValueError, match='Falta la columna'):
        calcular_metricas_ventas(pd.DataFrame({'precio': [100]}))


def test_importe_no_numerico():
    with pytest.raises(TypeError):
        calcular_metricas_ventas(pd.DataFrame({'venta': ['texto']}))


def test_importe_nulo():
    with pytest.raises(ValueError):
        calcular_metricas_ventas(pd.DataFrame({'venta': [100, None]}))
