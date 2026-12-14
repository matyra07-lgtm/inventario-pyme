# Inventario y Ventas para Pequeños Negocios

**Proyecto Integrador – Lógica de Programación**
**Tema:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas

## Integrante
- Alan Racines (trabajo individual)

## Fecha
13 de Diciembre de 2026

## Objetivo del sistema
Digitalizar el control de inventario y ventas de pequeños negocios (tiendas de barrio, emprendimientos) que hoy lo llevan en cuadernos, reduciendo errores, pérdidas por falta de stock y tiempo de registro.

## Funcionalidades
1. **Agregar productos** con nombre, precio, stock inicial y stock mínimo.
2. **Ver inventario** en tabla, con estado (OK / STOCK BAJO / AGOTADO).
3. **Buscar productos** por nombre o parte del nombre.
4. **Reabastecer** productos cuando llega mercadería.
5. **Registrar ventas** con varios productos, total, validación de stock y cálculo de cambio.
6. **Alertas de stock** para productos agotados o por debajo del mínimo.
7. **Reporte de ventas** con total vendido y producto más vendido.
8. **Eliminar productos** con confirmación.
9. **Persistencia:** los datos se guardan automáticamente en `datos_inventario.json`.

## Conceptos de la asignatura aplicados
- Variables, tipos de datos, listas y diccionarios
- Estructuras condicionales (`if / elif / else`)
- Estructuras repetitivas (`while`, `for`)
- Funciones y modularización del código
- Validación de entradas y manejo de errores (`try / except`)
- Lectura y escritura de archivos (JSON)
- Control de versiones con Git y GitHub

## Estructura del repositorio
```
inventario-pyme/
├── main.py            # Código completo del sistema
├── README.md          # Este archivo
└── diagramas/         # Casos de uso, flujo y arquitectura
```

## Cómo ejecutar
Requisitos: Python 3.8 o superior (no necesita librerías externas).

```bash
python main.py
```

## Impacto tecnológico en la sociedad
Las soluciones informáticas sencillas permiten a pequeños emprendedores acceder a herramientas de gestión que antes eran exclusivas de grandes empresas, mejorando su organización y competitividad.

## Video Demostrativo
[Ver video en Google](https://drive.google.com/drive/folders/1oKLfMaom8Uoo-wfyDS9FW4zNXF3nDtmL?usp=drive_link)
