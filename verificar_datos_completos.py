#!/usr/bin/env python3
"""
Script para verificar y mostrar todos los datos del archivo Excel
Incluyendo todos los departamentos disponibles
"""

import pandas as pd
import numpy as np

def verificar_datos_completos():
    """Verificar y mostrar todos los datos del archivo Excel"""
    
    try:
        # Cargar el archivo Excel
        file_path = "data/raw/Libro1.xlsx"
        df = pd.read_excel(file_path)
        
        print("=== VERIFICACIÓN COMPLETA DE DATOS ===")
        print(f"Forma del dataset: {df.shape}")
        print(f"Columnas disponibles: {list(df.columns)}")
        
        print("\n=== INFORMACIÓN DEL DATASET ===")
        print(df.info())
        
        print("\n=== PRIMERAS 10 FILAS ===")
        print(df.head(10))
        
        print("\n=== ÚLTIMAS 10 FILAS ===")
        print(df.tail(10))
        
        print("\n=== DEPARTAMENTOS ÚNICOS ===")
        if 'Departamento' in df.columns:
            departamentos = df['Departamento'].unique()
            print(f"Total de departamentos: {len(departamentos)}")
            print("Lista de departamentos:")
            for i, dept in enumerate(departamentos, 1):
                print(f"{i:2d}. {dept}")
        elif 'Departamento ' in df.columns:  # Con espacio extra
            departamentos = df['Departamento '].unique()
            print(f"Total de departamentos: {len(departamentos)}")
            print("Lista de departamentos:")
            for i, dept in enumerate(departamentos, 1):
                print(f"{i:2d}. {dept}")
        else:
            print("No se encontró columna 'Departamento'")
            print("Columnas disponibles:")
            for col in df.columns:
                print(f"  - '{col}'")
        
        print("\n=== AÑOS DISPONIBLES ===")
        if 'Año' in df.columns:
            años = sorted(df['Año'].unique())
            print(f"Total de años: {len(años)}")
            print(f"Años: {años}")
        else:
            print("No se encontró columna 'Año'")
        
        print("\n=== ESTADÍSTICAS BÁSICAS ===")
        print(f"Total de filas: {len(df)}")
        print(f"Total de columnas: {len(df.columns)}")
        
        # Verificar si hay valores nulos
        print("\n=== VALORES NULOS ===")
        print(df.isnull().sum())
        
        # Mostrar algunas filas de ejemplo para diferentes departamentos
        if 'Departamento' in df.columns or 'Departamento ' in df.columns:
            col_dept = 'Departamento' if 'Departamento' in df.columns else 'Departamento '
            print(f"\n=== EJEMPLOS POR DEPARTAMENTO ===")
            for dept in departamentos[:5]:  # Mostrar solo los primeros 5
                print(f"\n--- {dept} ---")
                dept_data = df[df[col_dept] == dept]
                print(f"Filas para {dept}: {len(dept_data)}")
                print(dept_data.head(3))
        
        return df
        
    except Exception as e:
        print(f"Error al cargar los datos: {e}")
        return None

if __name__ == "__main__":
    verificar_datos_completos() 