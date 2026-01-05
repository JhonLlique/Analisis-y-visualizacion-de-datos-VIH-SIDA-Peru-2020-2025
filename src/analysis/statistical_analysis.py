"""
Módulo para análisis estadístico de datos VIH-SIDA Perú
"""

import pandas as pd
import numpy as np
from typing import Dict, Any

def basic_statistics(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Calcula estadísticas básicas del dataset
    
    Args:
        df: DataFrame a analizar
        
    Returns:
        Diccionario con estadísticas básicas
    """
    if df is None:
        return {}
    
    stats = {
        'total_registros': len(df),
        'columnas': list(df.columns),
        'tipos_datos': df.dtypes.to_dict(),
        'valores_nulos': df.isnull().sum().to_dict(),
        'estadisticas_numericas': df.describe().to_dict()
    }
    
    return stats

def analyze_categorical_columns(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Analiza columnas categóricas
    
    Args:
        df: DataFrame a analizar
        
    Returns:
        Diccionario con análisis de columnas categóricas
    """
    if df is None:
        return {}
    
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns
    
    analysis = {}
    for col in categorical_cols:
        analysis[col] = {
            'valores_unicos': df[col].nunique(),
            'distribucion': df[col].value_counts().to_dict(),
            'valores_nulos': df[col].isnull().sum()
        }
    
    return analysis

def generate_summary_report(df: pd.DataFrame) -> str:
    """
    Genera un reporte resumido del dataset
    
    Args:
        df: DataFrame a analizar
        
    Returns:
        String con el reporte resumido
    """
    if df is None:
        return "No hay datos para analizar"
    
    stats = basic_statistics(df)
    cat_analysis = analyze_categorical_columns(df)
    
    report = f"""
    === REPORTE RESUMEN DEL DATASET ===
    
    Información General:
    - Total de registros: {stats['total_registros']}
    - Total de columnas: {len(stats['columnas'])}
    
    Columnas disponibles: {', '.join(stats['columnas'])}
    
    Análisis de Columnas Categóricas:
    """
    
    for col, info in cat_analysis.items():
        report += f"\n- {col}: {info['valores_unicos']} valores únicos"
    
    return report 