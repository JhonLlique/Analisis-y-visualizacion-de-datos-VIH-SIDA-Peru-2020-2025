#!/usr/bin/env python3
"""
Script para verificar todas las hojas del archivo Excel y explorar diferentes estructuras
"""

import pandas as pd
import numpy as np
from pathlib import Path

def verificar_excel_completo():
    """Verificar todas las hojas del archivo Excel"""
    
    try:
        file_path = "data/raw/Libro1.xlsx"
        
        # Verificar si el archivo existe
        if not Path(file_path).exists():
            print(f"Error: El archivo {file_path} no existe")
            return None
        
        # Obtener todas las hojas del Excel
        excel_file = pd.ExcelFile(file_path)
        print("=== VERIFICACIÓN COMPLETA DEL ARCHIVO EXCEL ===")
        print(f"Archivo: {file_path}")
        print(f"Hojas disponibles: {excel_file.sheet_names}")
        
        # Analizar cada hoja
        for sheet_name in excel_file.sheet_names:
            print(f"\n{'='*60}")
            print(f"HOJA: {sheet_name}")
            print(f"{'='*60}")
            
            try:
                # Cargar la hoja
                df = pd.read_excel(file_path, sheet_name=sheet_name)
                
                print(f"Forma: {df.shape}")
                print(f"Columnas: {list(df.columns)}")
                
                # Mostrar primeras filas
                print("\nPrimeras 5 filas:")
                print(df.head())
                
                # Mostrar últimas filas
                print("\nÚltimas 5 filas:")
                print(df.tail())
                
                # Verificar departamentos si existe la columna
                if 'Departamento' in df.columns:
                    depts = df['Departamento'].unique()
                    print(f"\nDepartamentos únicos: {len(depts)}")
                    print("Lista completa:")
                    for i, dept in enumerate(depts, 1):
                        print(f"{i:2d}. {dept}")
                elif 'Departamento ' in df.columns:
                    depts = df['Departamento '].unique()
                    print(f"\nDepartamentos únicos: {len(depts)}")
                    print("Lista completa:")
                    for i, dept in enumerate(depts, 1):
                        print(f"{i:2d}. {dept}")
                
                # Verificar años si existe la columna
                if 'Año' in df.columns:
                    años = sorted(df['Año'].unique())
                    print(f"\nAños únicos: {len(años)}")
                    print(f"Años: {años}")
                
                # Verificar si hay valores nulos
                print(f"\nValores nulos por columna:")
                print(df.isnull().sum())
                
                # Mostrar información del dataset
                print(f"\nInformación del dataset:")
                print(df.info())
                
            except Exception as e:
                print(f"Error al procesar la hoja {sheet_name}: {e}")
        
        # Intentar leer el archivo de diferentes maneras
        print(f"\n{'='*60}")
        print("INTENTANDO DIFERENTES MÉTODOS DE LECTURA")
        print(f"{'='*60}")
        
        # Método 1: Sin especificar hoja
        try:
            df_all = pd.read_excel(file_path)
            print(f"\nMétodo 1 - Sin especificar hoja:")
            print(f"Forma: {df_all.shape}")
            print(f"Columnas: {list(df_all.columns)}")
            print("Primeras filas:")
            print(df_all.head())
        except Exception as e:
            print(f"Error método 1: {e}")
        
        # Método 2: Con header=None para ver si hay estructura diferente
        try:
            df_no_header = pd.read_excel(file_path, header=None)
            print(f"\nMétodo 2 - Sin header:")
            print(f"Forma: {df_no_header.shape}")
            print("Primeras filas:")
            print(df_no_header.head(10))
        except Exception as e:
            print(f"Error método 2: {e}")
        
        # Método 3: Con diferentes parámetros de skiprows
        for skip in [0, 1, 2, 3]:
            try:
                df_skip = pd.read_excel(file_path, skiprows=skip)
                print(f"\nMétodo 3 - Skiprows={skip}:")
                print(f"Forma: {df_skip.shape}")
                if len(df_skip) > 0:
                    print("Primeras filas:")
                    print(df_skip.head(3))
            except Exception as e:
                print(f"Error método 3 con skiprows={skip}: {e}")
        
        return excel_file
        
    except Exception as e:
        print(f"Error general: {e}")
        return None

if __name__ == "__main__":
    verificar_excel_completo() 