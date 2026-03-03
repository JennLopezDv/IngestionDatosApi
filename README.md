# 📦 Proyecto Integrador Big Data — Etapa de Ingesta de Datos
**Estudiante:** Jennifer López

---

## 📝 Descripción de la solución

Este proyecto implementa la etapa de **ingesta de datos** de un pipeline de Big Data. El script se conecta a la API pública [JSONPlaceholder](https://jsonplaceholder.typicode.com/users), extrae información de usuarios, la almacena en una base de datos **SQLite** y genera archivos de evidencia en formato **Excel** y **texto de auditoría**.

El proceso completo se automatiza mediante **GitHub Actions**, que ejecuta el script cada vez que se realiza un push al repositorio, dejando evidencia descargable de cada ejecución.

---

## 📁 Estructura del proyecto

```
Jennifer_lopez/
├── setup.py
├── README.md
├── .github/
│   └── workflows/
│       └── bigdata.yml
└── src/
    ├── ingestion.py
    ├── db/
    │   └── ingestion.db
    ├── static/
    │   └── auditoria/
    │       └── ingestion.txt
    └── xlsx/
        └── ingestion.xlsx
```

---

## ⚙️ Instrucciones de uso

### 1. Clonar el repositorio

```bash
git clone https://github.com/Jenn0407/Ingesti-nDatosAPI.git
cd Jennifer_lopez
```

### 2. Instalar dependencias

Con `setup.py`:
```bash
pip install -e .
```

O manualmente:
```bash
pip install requests pandas openpyxl
```

### 3. Ejecutar el script de ingesta

```bash
python src/ingestion.py
```

Al ejecutarse correctamente verás en consola:
```
✓ 10 registros extraídos del API.
✓ 10 registros guardados en la base de datos.
✓ Archivo Excel generado en src/xlsx/ingestion.xlsx
✓ Auditoría generada en src/static/auditoria/ingestion.txt
```

---

## 📂 Archivos generados

| Archivo               |  Ruta                                   |   Descripción 
|---                    |---                                      |---                        
| Base de datos         | `src/db/ingestion.db`                   | Contiene la tabla `usuarios` con los datos del API
| Muestra Excel         | `src/xlsx/ingestion.xlsx`               | Muestra representativa de los registros extraídos
| Auditoría             | `src/static/auditoria/ingestion.txt`    | Comparación entre registros del API y la base de datos

---

## 🤖 Automatización con GitHub Actions

El archivo `.github/workflows/bigdata.yml` configura un workflow que se ejecuta automáticamente en cada `push` a la rama `main`.

### ¿Qué hace el workflow?

1. Levanta una máquina virtual con Ubuntu en los servidores de GitHub
2. Instala Python 3.11 y las dependencias necesarias
3. Ejecuta `python src/ingestion.py`
4. Guarda los archivos generados como **artefactos descargables**

### ¿Cómo verificar la ejecución?

1. Ve a tu repositorio en GitHub
2. Haz clic en la pestaña **Actions**
3. Selecciona la ejecución más reciente del workflow **"Big Data Ingestion"**
4. Revisa los logs de cada paso para confirmar que no hubo errores
5. Al final de la página encontrarás la sección **Artifacts**, donde puedes descargar los archivos `ingestion.db`, `ingestion.xlsx` e `ingestion.txt` como evidencia de la ejecución

