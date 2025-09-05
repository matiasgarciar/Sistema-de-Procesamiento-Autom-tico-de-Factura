# Invoice Extractor — Ejemplo 4 (Sección 4.0.4)

Este repositorio contiene el código correspondiente al **Ejemplo 4** del TFG *Exploración de sistemas multi-agente en IA generativa*:  
**Extractor de facturas a dato estructurado (OCR, normalización y volcado a base de datos)**.

El sistema procesa facturas en distintos formatos, realiza **OCR** cuando es necesario, **normaliza** los campos (proveedor, fecha, líneas de producto, impuestos, totales, etc.) y prepara un **volcado a base de datos**/CSV.

---

## 📂 Estructura del repositorio

- `src/sistema_de_procesamiento_automatico_de_facturas/`
  - `main.py` → punto de entrada del sistema  
  - `crew.py` → definición de la crew y orquestación  
  - `config/agents.yaml` → configuración de agentes (roles, objetivos)  
  - `config/tasks.yaml` → configuración de tareas asignadas  
  - `tools/` → herramientas de extracción/normalización  
- `knowledge/` → prompts/preferencias auxiliares (si aplica)  
- `pyproject.toml` → metadatos del proyecto  
- `requirements.txt` → dependencias mínimas (para instalación con `pip`)  
- `.env.example` → plantilla de credenciales y claves API  
- `.gitignore` → exclusiones recomendadas (para no subir `.env`, `.venv`, cachés, etc.)

---

## ⚙️ Instalación y uso

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/matiasgarciar/Latest-AI-Development.git
   cd Latest-AI-Development/Invoice-Extractor
   ```

2. **(Opcional) Crear un entorno virtual:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Linux/Mac
   .venv\Scripts\activate      # Windows
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar variables de entorno:**
   ```bash
   cp .env.example .env
   ```
   Después edita el archivo `.env` y añade tus claves (si usas APIs de OCR/búsqueda):
   ```ini
   OPENAI_API_KEY=sk-...
   SERPER_API_KEY=...
   ```

5. **Ejecutar el sistema (ejemplo):**
   ```bash
   python src/sistema_de_procesamiento_automatico_de_facturas/main.py      --input_path "data/facturas/"      --output_path "outputs/facturas_normalizadas.csv"
   ```

---

## 🔗 Relación con la memoria

Este ejemplo implementa el flujo descrito en la **Sección 4.0.4**, con:  
- **OCR** para documentos escaneados o imágenes.  
- **Normalización de campos** a un esquema común.  
- **Volcado a base de datos/CSV** para su explotación analítica.

---

✍️ Autor: **Matías García**  
📖 Trabajo Fin de Grado – *Exploración de sistemas multi-agente en IA generativa*
