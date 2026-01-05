#!/usr/bin/env python3
"""
Script principal del proyecto VIH-SIDA Perú 2020-2025
Orquesta todo el flujo de trabajo de análisis de datos
"""

import sys
import os
from pathlib import Path

# Agregar el directorio src al path
sys.path.append(str(Path(__file__).parent))

def main():
    """Función principal del proyecto"""
    print("=== PROYECTO VIH-SIDA PERÚ 2020-2025 ===")
    print("Iniciando análisis de datos...")
    
    # Aquí se importarían y ejecutarían los módulos principales
    # from data_processing import process_data
    # from analysis import analyze_data
    # from visualization import create_visualizations
    
    print("Análisis completado exitosamente!")

if __name__ == "__main__":
    main() 