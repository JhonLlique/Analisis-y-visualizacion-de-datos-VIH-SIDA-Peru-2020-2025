# Proyecto VIH-SIDA Perú 2020-2025

## Descripción
Análisis y visualización de datos relacionados con el VIH-SIDA en Perú para el período 2020-2025.

## Estructura del Proyecto
```
├── src/                    # Código fuente
│   ├── data_processing/    # Procesamiento de datos
│   ├── analysis/          # Análisis estadístico
│   └── visualization/     # Visualizaciones y gráficos
├── data/                  # Datos del proyecto
│   ├── raw/              # Datos originales
│   ├── processed/        # Datos procesados
│   └── external/         # Datos externos
├── notebooks/            # Jupyter notebooks para análisis exploratorio
├── reports/              # Reportes y resultados
├── assets/               # Recursos estáticos (imágenes, estilos)
├── requirements.txt      # Dependencias de Python
└── config/              # Archivos de configuración
```

## Instalación
```bash
pip install -r requirements.txt
```

## Uso
1. Ejecutar el script principal: `python src/main.py`
2. Para análisis exploratorio, abrir notebooks en la carpeta `notebooks/`

## Dependencias
- Python 3.8+
- pandas
- numpy
- matplotlib
- seaborn
- openpyxl (para archivos Excel)

## Licencia
Este proyecto está bajo la Licencia MIT. 