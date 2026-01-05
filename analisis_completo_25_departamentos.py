#!/usr/bin/env python3
"""
Análisis Completo de Datos VIH-SIDA Perú 2020-2025
Análisis de casos anuales por departamento con visualizaciones y recomendaciones
CONSOLIDANDO TODOS LOS 25 DEPARTAMENTOS
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Configurar matplotlib para gráficos en español
plt.rcParams['font.size'] = 12
plt.rcParams['axes.unicode_minus'] = False
sns.set_style("whitegrid")

def cargar_todos_los_departamentos():
    """Cargar datos de todas las hojas del Excel (25 departamentos)"""
    try:
        file_path = "data/raw/Libro1.xlsx"
        
        # Obtener todas las hojas del Excel
        excel_file = pd.ExcelFile(file_path)
        print(f"=== CARGANDO DATOS DE {len(excel_file.sheet_names)} DEPARTAMENTOS ===")
        print(f"Hojas disponibles: {excel_file.sheet_names}")
        
        # Lista para almacenar todos los DataFrames
        all_dfs = []
        
        # Procesar cada hoja
        for sheet_name in excel_file.sheet_names:
            try:
                # Cargar la hoja
                df = pd.read_excel(file_path, sheet_name=sheet_name)
                
                # Verificar que tenga la estructura correcta
                if len(df.columns) >= 5 and 'Departamento' in df.columns[0]:
                    # Limpiar nombres de columnas
                    df.columns = df.columns.str.strip()
                    
                    # Agregar el departamento si no está en la columna
                    if df.columns[0] == 'Departamento':
                        df['Departamento'] = sheet_name
                    
                    # Seleccionar solo las columnas necesarias
                    df_clean = df[['Departamento', 'Año', 'Casos VIH', 'Casos Sida']].copy()
                    
                    # Agregar a la lista
                    all_dfs.append(df_clean)
                    print(f"✓ {sheet_name}: {len(df_clean)} filas cargadas")
                else:
                    print(f"⚠ {sheet_name}: Estructura no válida")
                    
            except Exception as e:
                print(f"✗ {sheet_name}: Error - {e}")
        
        # Consolidar todos los DataFrames
        if all_dfs:
            df_consolidado = pd.concat(all_dfs, ignore_index=True)
            print(f"\n=== DATOS CONSOLIDADOS ===")
            print(f"Total de filas: {len(df_consolidado)}")
            print(f"Total de departamentos: {df_consolidado['Departamento'].nunique()}")
            print(f"Total de años: {df_consolidado['Año'].nunique()}")
            
            return df_consolidado
        else:
            print("No se pudieron cargar datos de ninguna hoja")
            return None
            
    except Exception as e:
        print(f"Error al cargar los datos: {e}")
        return None

def limpiar_datos(df):
    """Limpiar y preparar los datos para análisis"""
    if df is None:
        return None
    
    # Crear una copia para no modificar el original
    df_clean = df.copy()
    
    # Verificar si hay valores nulos
    print("\n=== VERIFICACIÓN DE VALORES NULOS ===")
    print(df_clean.isnull().sum())
    
    # Eliminar filas con valores nulos si existen
    if df_clean.isnull().sum().sum() > 0:
        df_clean = df_clean.dropna()
        print(f"\nFilas después de eliminar valores nulos: {df_clean.shape}")
    
    # Verificar tipos de datos
    df_clean['Año'] = pd.to_numeric(df_clean['Año'], errors='coerce')
    df_clean['Casos VIH'] = pd.to_numeric(df_clean['Casos VIH'], errors='coerce')
    df_clean['Casos Sida'] = pd.to_numeric(df_clean['Casos Sida'], errors='coerce')
    
    # Eliminar filas con años o casos inválidos
    df_clean = df_clean.dropna()
    
    print(f"\nDataset final: {df_clean.shape}")
    print(f"Departamentos únicos: {df_clean['Departamento'].nunique()}")
    print(f"Años únicos: {sorted(df_clean['Año'].unique())}")
    
    return df_clean

def calcular_totales_nacionales(df):
    """Calcular totales nacionales por año para VIH y SIDA"""
    print("\n=== TOTALES NACIONALES POR AÑO ===")
    
    # Agrupar por año y sumar casos de VIH y SIDA
    totales_anuales = df.groupby('Año').agg({
        'Casos VIH': 'sum',
        'Casos Sida': 'sum'
    }).reset_index()
    
    # Renombrar columnas para mayor claridad
    totales_anuales.columns = ['Año', 'VIH', 'SIDA']
    
    print(totales_anuales)
    return totales_anuales

def calcular_tasa_variacion(totales_anuales):
    """Calcular tasa de variación anual y destacar cambios importantes"""
    print("\n=== TASA DE VARIACIÓN ANUAL ===")
    
    # Calcular tasas de variación
    tasas_vih = []
    tasas_sida = []
    
    for i in range(1, len(totales_anuales)):
        # Tasa de variación VIH
        if totales_anuales.iloc[i-1]['VIH'] > 0:
            tasa_vih = ((totales_anuales.iloc[i]['VIH'] - totales_anuales.iloc[i-1]['VIH']) / 
                        totales_anuales.iloc[i-1]['VIH']) * 100
        else:
            tasa_vih = 0
        tasas_vih.append(tasa_vih)
        
        # Tasa de variación SIDA
        if totales_anuales.iloc[i-1]['SIDA'] > 0:
            tasa_sida = ((totales_anuales.iloc[i]['SIDA'] - totales_anuales.iloc[i-1]['SIDA']) / 
                         totales_anuales.iloc[i-1]['SIDA']) * 100
        else:
            tasa_sida = 0
        tasas_sida.append(tasa_sida)
    
    # Crear DataFrame con tasas de variación
    tasas_df = pd.DataFrame({
        'Año': totales_anuales['Año'][1:],
        'Tasa_Variacion_VIH': tasas_vih,
        'Tasa_Variacion_SIDA': tasas_sida
    })
    
    print(tasas_df)
    
    # Identificar años de mayor cambio
    print("\n=== AÑOS DE MAYOR CAMBIO ===")
    
    # Mayor incremento VIH
    max_incremento_vih = tasas_df.loc[tasas_df['Tasa_Variacion_VIH'].idxmax()]
    print(f"Mayor incremento VIH: {max_incremento_vih['Año']} ({max_incremento_vih['Tasa_Variacion_VIH']:.1f}%)")
    
    # Mayor incremento SIDA
    max_incremento_sida = tasas_df.loc[tasas_df['Tasa_Variacion_SIDA'].idxmax()]
    print(f"Mayor incremento SIDA: {max_incremento_sida['Año']} ({max_incremento_sida['Tasa_Variacion_SIDA']:.1f}%)")
    
    # Mayor disminución VIH
    min_incremento_vih = tasas_df.loc[tasas_df['Tasa_Variacion_VIH'].idxmin()]
    print(f"Mayor disminución VIH: {min_incremento_vih['Año']} ({min_incremento_vih['Tasa_Variacion_VIH']:.1f}%)")
    
    # Mayor disminución SIDA
    min_incremento_sida = tasas_df.loc[tasas_df['Tasa_Variacion_SIDA'].idxmin()]
    print(f"Mayor disminución SIDA: {min_incremento_sida['Año']} ({min_incremento_sida['Tasa_Variacion_SIDA']:.1f}%)")
    
    return tasas_df

def identificar_departamentos_principales(df):
    """Identificar los 5 departamentos con mayor número acumulado de casos"""
    print("\n=== TOP 5 DEPARTAMENTOS POR CASOS ACUMULADOS ===")
    
    # Calcular totales acumulados por departamento
    totales_por_dept = df.groupby('Departamento').agg({
        'Casos VIH': 'sum',
        'Casos Sida': 'sum'
    }).reset_index()
    
    # Top 5 VIH
    top5_vih = totales_por_dept.nlargest(5, 'Casos VIH')[['Departamento', 'Casos VIH']]
    print("\nTop 5 Departamentos - VIH:")
    print(top5_vih)
    
    # Top 5 SIDA
    top5_sida = totales_por_dept.nlargest(5, 'Casos Sida')[['Departamento', 'Casos Sida']]
    print("\nTop 5 Departamentos - SIDA:")
    print(top5_sida)
    
    return totales_por_dept, top5_vih, top5_sida

def generar_graficos(df, totales_anuales, top5_vih, top5_sida):
    """Generar todos los gráficos solicitados"""
    print("\n=== GENERANDO GRÁFICOS ===")
    
    # Crear directorio para guardar gráficos
    Path("reports").mkdir(exist_ok=True)
    
    # 1. Evolución nacional anual
    plt.figure(figsize=(12, 6))
    plt.plot(totales_anuales['Año'], totales_anuales['VIH'], 'o-', linewidth=2, markersize=8, label='VIH', color='#2E86AB')
    plt.plot(totales_anuales['Año'], totales_anuales['SIDA'], 's-', linewidth=2, markersize=8, label='SIDA', color='#A23B72')
    plt.xlabel('Año')
    plt.ylabel('Número de Casos')
    plt.title('Evolución Nacional Anual de Casos VIH y SIDA en Perú (2020-2025)\n25 Departamentos')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('reports/evolucion_nacional_anual_25dept.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 2. Mapa de calor por departamento y año
    # Preparar datos para el heatmap
    heatmap_data = df.pivot(index='Departamento', columns='Año', values='Casos VIH')
    
    plt.figure(figsize=(16, 12))
    sns.heatmap(heatmap_data, annot=True, fmt='.0f', cmap='YlOrRd', 
                cbar_kws={'label': 'Número de Casos VIH'})
    plt.title('Mapa de Calor: Casos VIH por Departamento y Año (2020-2025)\n25 Departamentos')
    plt.xlabel('Año')
    plt.ylabel('Departamento')
    plt.tight_layout()
    plt.savefig('reports/heatmap_vih_25dept.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Mapa de calor para SIDA
    heatmap_sida = df.pivot(index='Departamento', columns='Año', values='Casos Sida')
    
    plt.figure(figsize=(16, 12))
    sns.heatmap(heatmap_sida, annot=True, fmt='.0f', cmap='YlOrRd', 
                cbar_kws={'label': 'Número de Casos SIDA'})
    plt.title('Mapa de Calor: Casos SIDA por Departamento y Año (2020-2025)\n25 Departamentos')
    plt.xlabel('Año')
    plt.ylabel('Departamento')
    plt.tight_layout()
    plt.savefig('reports/heatmap_sida_25dept.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 3. Gráfico de barras comparando casos acumulados
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))
    
    # Gráfico VIH
    ax1.bar(top5_vih['Departamento'], top5_vih['Casos VIH'], color='#2E86AB', alpha=0.8)
    ax1.set_title('Top 5 Departamentos - Casos Acumulados VIH (2020-2025)')
    ax1.set_xlabel('Departamento')
    ax1.set_ylabel('Total de Casos')
    ax1.tick_params(axis='x', rotation=45)
    
    # Gráfico SIDA
    ax2.bar(top5_sida['Departamento'], top5_sida['Casos Sida'], color='#A23B72', alpha=0.8)
    ax2.set_title('Top 5 Departamentos - Casos Acumulados SIDA (2020-2025)')
    ax2.set_xlabel('Departamento')
    ax2.set_ylabel('Total de Casos')
    ax2.tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig('reports/top5_departamentos_25dept.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 4. Gráfico de evolución por departamento (top 10)
    top10_dept = df.groupby('Departamento')['Casos VIH'].sum().nlargest(10).index
    
    plt.figure(figsize=(16, 10))
    for dept in top10_dept:
        dept_data = df[df['Departamento'] == dept].sort_values('Año')
        plt.plot(dept_data['Año'], dept_data['Casos VIH'], 'o-', linewidth=2, markersize=4, label=dept, alpha=0.8)
    
    plt.xlabel('Año')
    plt.ylabel('Número de Casos VIH')
    plt.title('Evolución de Casos VIH por Departamento (Top 10) - 2020-2025')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('reports/evolucion_top10_dept_25dept.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("✓ Todos los gráficos han sido generados y guardados en la carpeta 'reports'")

def generar_analisis_escrito(df, totales_anuales, tasas_df, top5_vih, top5_sida):
    """Generar análisis escrito de los resultados"""
    print("\n" + "="*80)
    print("ANÁLISIS COMPLETO DE DATOS VIH-SIDA PERÚ 2020-2025 - 25 DEPARTAMENTOS")
    print("="*80)
    
    # Análisis de tendencias nacionales
    print("\n1. ANÁLISIS DE TENDENCIAS NACIONALES")
    print("-" * 50)
    
    # Calcular estadísticas básicas
    total_vih_periodo = totales_anuales['VIH'].sum()
    total_sida_periodo = totales_anuales['SIDA'].sum()
    
    print(f"• Total de casos VIH en el período 2020-2025: {total_vih_periodo:,}")
    print(f"• Total de casos SIDA en el período 2020-2025: {total_sida_periodo:,}")
    print(f"• Promedio anual de casos VIH: {totales_anuales['VIH'].mean():.0f}")
    print(f"• Promedio anual de casos SIDA: {totales_anuales['SIDA'].mean():.0f}")
    print(f"• Total de departamentos analizados: {df['Departamento'].nunique()}")
    
    # Análisis de variación anual
    print("\n2. ANÁLISIS DE VARIACIÓN ANUAL")
    print("-" * 50)
    
    for _, row in tasas_df.iterrows():
        print(f"• {row['Año']}: VIH {row['Tasa_Variacion_VIH']:+.1f}%, SIDA {row['Tasa_Variacion_SIDA']:+.1f}%")
    
    # Análisis regional
    print("\n3. ANÁLISIS REGIONAL")
    print("-" * 50)
    
    print("Top 5 Departamentos - VIH:")
    for _, row in top5_vih.iterrows():
        print(f"  • {row['Departamento']}: {row['Casos VIH']:,} casos")
    
    print("\nTop 5 Departamentos - SIDA:")
    for _, row in top5_sida.iterrows():
        print(f"  • {row['Departamento']}: {row['Casos Sida']:,} casos")
    
    # Análisis de distribución regional
    print("\n4. ANÁLISIS DE DISTRIBUCIÓN REGIONAL")
    print("-" * 50)
    
    # Calcular estadísticas por departamento
    stats_por_dept = df.groupby('Departamento').agg({
        'Casos VIH': ['sum', 'mean', 'std'],
        'Casos Sida': ['sum', 'mean', 'std']
    }).round(2)
    
    print("Estadísticas por departamento (primeros 10):")
    print(stats_por_dept.head(10))
    
    # Interpretación y posibles causas
    print("\n5. INTERPRETACIÓN Y POSIBLES CAUSAS")
    print("-" * 50)
    
    print("• Las variaciones anuales pueden estar influenciadas por:")
    print("  - Cambios en la capacidad de detección y diagnóstico")
    print("  - Implementación de programas de prevención")
    print("  - Impacto de la pandemia COVID-19 en servicios de salud")
    print("  - Cambios en políticas de salud pública")
    print("  - Mejoras en sistemas de registro y reporte")
    
    print("\n• Las diferencias regionales pueden deberse a:")
    print("  - Densidad poblacional y urbanización")
    print("  - Acceso a servicios de salud")
    print("  - Factores socioeconómicos")
    print("  - Programas de prevención específicos por región")
    print("  - Diferencias en estigma y acceso a pruebas")
    print("  - Factores geográficos y de conectividad")
    
    # Recomendaciones
    print("\n6. RECOMENDACIONES PARA POLÍTICAS PÚBLICAS")
    print("-" * 50)
    
    print("• Fortalecimiento de programas de prevención:")
    print("  - Campañas educativas masivas en departamentos con mayor incidencia")
    print("  - Acceso universal a pruebas de VIH")
    print("  - Distribución gratuita de preservativos")
    
    print("\n• Mejora en servicios de salud:")
    print("  - Capacitación de personal de salud en departamentos prioritarios")
    print("  - Implementación de pruebas rápidas en zonas remotas")
    print("  - Fortalecimiento de la atención integral")
    
    print("\n• Intervenciones específicas por región:")
    print("  - Programas focalizados en los 5 departamentos con mayor carga")
    print("  - Colaboración con organizaciones locales")
    print("  - Monitoreo continuo de indicadores regionales")
    
    print("\n• Políticas de reducción de estigma:")
    print("  - Campañas de sensibilización comunitaria")
    print("  - Capacitación en derechos humanos para personal de salud")
    print("  - Participación de personas viviendo con VIH en diseño de políticas")
    
    print("\n• Intervenciones específicas por departamento:")
    print("  - Análisis de factores de riesgo específicos por región")
    print("  - Adaptación de estrategias según contexto local")
    print("  - Fortalecimiento de redes de apoyo comunitario")
    
    print("\n" + "="*80)

def main():
    """Función principal del análisis"""
    print("=== ANÁLISIS COMPLETO DE DATOS VIH-SIDA PERÚ 2020-2025 - 25 DEPARTAMENTOS ===")
    print("=" * 80)
    
    # 1. Cargar datos de todos los departamentos
    df = cargar_todos_los_departamentos()
    if df is None:
        return
    
    # 2. Limpiar datos
    df_clean = limpiar_datos(df)
    if df_clean is None:
        return
    
    # 3. Calcular totales nacionales
    totales_anuales = calcular_totales_nacionales(df_clean)
    
    # 4. Calcular tasas de variación
    tasas_df = calcular_tasa_variacion(totales_anuales)
    
    # 5. Identificar departamentos principales
    totales_por_dept, top5_vih, top5_sida = identificar_departamentos_principales(df_clean)
    
    # 6. Generar gráficos
    generar_graficos(df_clean, totales_anuales, top5_vih, top5_sida)
    
    # 7. Generar análisis escrito
    generar_analisis_escrito(df_clean, totales_anuales, tasas_df, top5_vih, top5_sida)
    
    print("\n=== ANÁLISIS COMPLETADO EXITOSAMENTE ===")
    print("Revisa la carpeta 'reports' para ver todos los gráficos generados")
    print(f"Total de departamentos analizados: {df_clean['Departamento'].nunique()}")

if __name__ == "__main__":
    main() 