# Estructura del Proyecto VIH-SIDA Perú 2020-2025

## Descripción General
Este documento describe la estructura organizada del proyecto de análisis de datos relacionados con VIH-SIDA en Perú para el período 2020-2025.

## Estructura de Directorios

```
Perú-VIH-SIDA-2020-2025/
├── 📁 src/                          # Código fuente principal
│   ├── 📁 data_processing/          # Procesamiento de datos
│   │   ├── __init__.py
│   │   └── data_loader.py          # Carga y limpieza de datos
│   ├── 📁 analysis/                 # Análisis estadístico
│   │   ├── __init__.py
│   │   └── statistical_analysis.py # Análisis estadístico básico
│   ├── 📁 visualization/            # Visualizaciones
│   │   ├── __init__.py
│   │   └── charts.py               # Generación de gráficos
│   ├── __init__.py
│   └── main.py                     # Script principal
├── 📁 data/                         # Datos del proyecto
│   ├── 📁 raw/                      # Datos originales
│   │   └── Libro1.xlsx             # Archivo Excel original
│   ├── 📁 processed/                # Datos procesados
│   └── 📁 external/                 # Datos externos
├── 📁 notebooks/                    # Jupyter notebooks
│   └── 01_analisis_exploratorio.ipynb
├── 📁 reports/                      # Reportes y resultados
├── 📁 assets/                       # Recursos estáticos
├── 📁 config/                       # Configuración
│   └── config.py                    # Configuración del proyecto
├── requirements.txt                  # Dependencias de Python
├── README.md                        # Documentación principal
├── .gitignore                       # Archivos a ignorar en Git
├── ESTRUCTURA_PROYECTO.md           # Este archivo
└── ejemplo_uso.py                   # Script de ejemplo
```

## Descripción de Componentes

### 📁 src/ (Código Fuente)
- **data_processing/**: Módulos para cargar, limpiar y preparar datos
- **analysis/**: Módulos para análisis estadístico y exploratorio
- **visualization/**: Módulos para crear gráficos y visualizaciones
- **main.py**: Script principal que orquesta todo el flujo de trabajo

### 📁 data/ (Datos)
- **raw/**: Contiene los datos originales (Libro1.xlsx)
- **processed/**: Para datos limpios y procesados
- **external/**: Para datos de fuentes externas

### 📁 notebooks/ (Análisis Exploratorio)
- Notebooks de Jupyter para análisis interactivo
- Análisis exploratorio inicial de datos

### 📁 reports/ (Resultados)
- Gráficos generados automáticamente
- Reportes de análisis
- Visualizaciones finales

### 📁 config/ (Configuración)
- Configuración centralizada del proyecto
- Rutas de archivos y parámetros

## Flujo de Trabajo Recomendado

1. **Preparación de Datos**
   - Colocar archivos Excel en `data/raw/`
   - Usar módulos de `data_processing/` para limpiar datos

2. **Análisis Exploratorio**
   - Usar notebooks en `notebooks/` para explorar datos
   - Identificar patrones y características importantes

3. **Análisis Estadístico**
   - Usar módulos de `analysis/` para análisis formal
   - Generar estadísticas descriptivas

4. **Visualización**
   - Usar módulos de `visualization/` para crear gráficos
   - Los gráficos se guardan automáticamente en `reports/`

5. **Generación de Reportes**
   - Combinar análisis y visualizaciones
   - Documentar hallazgos importantes

## Uso del Proyecto

### Instalación de Dependencias
```bash
pip install -r requirements.txt
```

### Ejecución del Script Principal
```bash
python src/main.py
```

### Ejecución del Ejemplo
```bash
python ejemplo_uso.py
```

### Análisis Exploratorio
```bash
jupyter notebook notebooks/01_analisis_exploratorio.ipynb
```

## Ventajas de esta Estructura

✅ **Organización Clara**: Separación lógica de responsabilidades
✅ **Reutilización**: Módulos independientes y reutilizables
✅ **Mantenibilidad**: Fácil de mantener y actualizar
✅ **Escalabilidad**: Fácil agregar nuevas funcionalidades
✅ **Colaboración**: Estructura estándar para trabajo en equipo
✅ **Documentación**: README y documentación clara

## Próximos Pasos

1. **Instalar dependencias**: `pip install -r requirements.txt`
2. **Ejecutar ejemplo**: `python ejemplo_uso.py`
3. **Explorar datos**: Abrir notebook de análisis exploratorio
4. **Personalizar análisis**: Modificar módulos según necesidades específicas
5. **Agregar funcionalidades**: Extender módulos existentes

## Contacto y Soporte

Para preguntas o sugerencias sobre la estructura del proyecto, revisa la documentación o consulta con el equipo de desarrollo. 