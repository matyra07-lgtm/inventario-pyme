# Guía de commits para GitHub (paso a paso)

La consigna evalúa el uso de control de versiones, así que conviene subir el proyecto en varios commits pequeños.

## 1. Configuración inicial (una sola vez)
```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu_correo@ejemplo.com"
```

## 2. Crear el repositorio
1. En github.com, clic en **New repository** y ponle el nombre `inventario-pyme`.
2. Déjalo **público** (o privado y agrega a tu docente si lo pide).
3. Luego, en tu carpeta local:
```bash
git init
git branch -M main
git remote add origin https://github.com/TU_USUARIO/inventario-pyme.git
```

## 3. Commits sugeridos (uno por avance)
```bash
git add .gitignore README.md
git commit -m "Agrega README inicial y .gitignore"

git add docs/cronograma.md
git commit -m "Agrega cronograma de actividades"

git add diagramas/
git commit -m "Agrega diagramas de casos de uso, flujo y arquitectura"

git add main.py
git commit -m "Agrega programa de inventario y ventas"

git add README.md
git commit -m "Actualiza README con integrantes y fecha"

git push -u origin main
```

## 4. Mientras desarrollas
Después de cada mejora (una función nueva, un arreglo, comentarios):
```bash
git add .
git commit -m "Describe brevemente qué cambió"
git push
```
