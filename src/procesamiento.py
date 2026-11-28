"""Funciones para el procesamiento de datos de ventas."""

import pandas as pd


def calcular_metricas_ventas(dataframe: pd.DataFrame) -> dict:
    """Calcula el total, promedio y cantidad de registros de ventas.

    Args:
        dataframe (pd.DataFrame): Tabla con una columna numerica llamada
            'venta', que contiene el importe de cada venta.

    Returns:
        dict: Total de ventas (float), promedio de ventas (float) y
            cantidad de ventas (int). Si no hay registros, devuelve ceros.

    Raises:
        TypeError: Si el argumento no es un DataFrame o la columna no es numerica.
        ValueError: Si faltan la columna 'venta' o importes validos.
    """
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError('Se requiere un DataFrame de pandas.')

    if len(dataframe.index) == 0:
        return {'total_ventas': 0.0, 'promedio_ventas': 0.0, 'cantidad_ventas': 0}

    if 'venta' not in dataframe.columns:
        raise ValueError("Falta la columna 'venta'.")

    ventas = dataframe['venta']
    if not pd.api.types.is_numeric_dtype(ventas) or pd.api.types.is_bool_dtype(ventas) or pd.api.types.is_complex_dtype(ventas):
        raise TypeError("La columna 'venta' debe contener importes numericos reales.")
    if ventas.isna().any() or ventas.isin([float('inf'), float('-inf')]).any():
        raise ValueError('Los importes deben ser finitos y no nulos.')

    return {
        'total_ventas': float(ventas.sum()),
        'promedio_ventas': float(ventas.mean()),
        'cantidad_ventas': len(ventas),
    }
