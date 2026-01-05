"""
Módulo para crear visualizaciones de datos VIH-SIDA Perú
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from pathlib import Path

# Configurar estilo de matplotlib para gráficos en español
plt.rcParams['font.size'] = 10
plt.rcParams['axes.unicode_minus'] = False

def create_basic_charts(df: pd.DataFrame, output_dir: str = "reports"):
    """
    Crea gráficos básicos del dataset
    
    Args:
        df: DataFrame a visualizar
        output_dir: Directorio para guardar los gráficos
    """
    if df is None:
        print("No hay datos para visualizar")
        return
    
    # Crear directorio de salida si no existe
    Path(output_dir).mkdir(exist_ok=True)
    
    # Configurar el estilo de seaborn
    sns.set_style("whitegrid")
    
    # 1. Gráfico de valores nulos
    plt.figure(figsize=(12, 6))
    null_counts = df.isnull().sum()
    null_counts = null_counts[null_counts > 0]
    
    if len(null_counts) > 0:
        plt.subplot(1, 2, 1)
        null_counts.plot(kind='bar', color='salmon')
        plt.title('Valores Nulos por Columna')
        plt.xticks(rotation=45)
        plt.ylabel('Cantidad de Valores Nulos')
    
    # 2. Distribución de tipos de datos
    plt.subplot(1, 2, 2)
    df.dtypes.value_counts().plot(kind='pie', autopct='%1.1f%%')
    plt.title('Distribución de Tipos de Datos')
    
    plt.tight_layout()
    plt.savefig(f"{output_dir}/overview_charts.png", dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"Gráficos básicos guardados en: {output_dir}/overview_charts.png")

def create_categorical_analysis(df: pd.DataFrame, output_dir: str = "reports"):
    """
    Crea análisis visual de columnas categóricas
    
    Args:
        df: DataFrame a analizar
        output_dir: Directorio para guardar los gráficos
    """
    if df is None:
        return
    
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns
    
    if len(categorical_cols) == 0:
        print("No hay columnas categóricas para analizar")
        return
    
    # Crear directorio de salida si no existe
    Path(output_dir).mkdir(exist_ok=True)
    
    # Configurar subplots
    n_cols = min(2, len(categorical_cols))
    n_rows = (len(categorical_cols) + 1) // 2
    
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 5*n_rows))
    if n_rows == 1:
        axes = [axes] if n_cols == 1 else axes
    else:
        axes = axes.flatten()
    
    for i, col in enumerate(categorical_cols):
        if i < len(axes):
            ax = axes[i]
            value_counts = df[col].value_counts().head(10)  # Top 10 valores
            
            value_counts.plot(kind='bar', ax=ax, color='skyblue')
            ax.set_title(f'Distribución de {col}')
            ax.set_xlabel('Valores')
            ax.set_ylabel('Frecuencia')
            ax.tick_params(axis='x', rotation=45)
    
    # Ocultar subplots vacíos
    for i in range(len(categorical_cols), len(axes)):
        axes[i].set_visible(False)
    
    plt.tight_layout()
    plt.savefig(f"{output_dir}/categorical_analysis.png", dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"Análisis categórico guardado en: {output_dir}/categorical_analysis.png")

def save_charts_summary(df: pd.DataFrame, output_dir: str = "reports"):
    """
    Guarda un resumen de todos los gráficos generados
    
    Args:
        df: DataFrame analizado
        output_dir: Directorio de salida
    """
    if df is None:
        return
    
    # Crear directorio de salida si no existe
    Path(output_dir).mkdir(exist_ok=True)
    
    # Generar todos los gráficos
    create_basic_charts(df, output_dir)
    create_categorical_analysis(df, output_dir)
    
    print("Todos los gráficos han sido generados exitosamente!") 