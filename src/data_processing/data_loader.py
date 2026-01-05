"""
Módulo para cargar y procesar datos del proyecto VIH-SIDA Perú
"""

import pandas as pd
import numpy as np
from pathlib import Path

def load_excel_data(file_path: str) -> pd.DataFrame:
    """
    Carga datos desde un archivo Excel
    
    Args:
        file_path: Ruta al archivo Excel
        
    Returns:
        DataFrame con los datos cargados
    """
    try:
        df = pd.read_excel(file_path)
        print(f"Datos cargados exitosamente desde: {file_path}")
        print(f"Forma del dataset: {df.shape}")
        return df
    except Exception as e:
        print(f"Error al cargar el archivo: {e}")
        return None

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpia y prepara los datos para análisis
    
    Args:
        df: DataFrame original
        
    Returns:
        DataFrame limpio
    """
    if df is None:
        return None
    
    # Eliminar filas duplicadas
    df_clean = df.drop_duplicates()
    
    # Eliminar filas con valores nulos en columnas críticas
    # df_clean = df_clean.dropna(subset=['columnas_importantes'])
    
    print(f"Datos limpios: {df_clean.shape}")
    return df_clean

def save_processed_data(df: pd.DataFrame, output_path: str):
    """
    Guarda los datos procesados
    
    Args:
        df: DataFrame a guardar
        output_path: Ruta de salida
    """
    try:
        df.to_csv(output_path, index=False)
        print(f"Datos guardados en: {output_path}")
    except Exception as e:
        print(f"Error al guardar: {e}") 