# LangChain Learning

Bitácora de  aprendizaje de LangChain. Registro qué hice, qué cambié respecto al curso original y qué errores encontré.

## Curso base

- **Curso:** [LangChain for Beginners (Microsoft)](https://github.com/microsoft/langchain-for-beginners)
- **Lenguaje:** Python 3.10 o superior (yo uso 3.11)
- **Capítulos:** 00 Setup, 01 Introducción, 02 Chat models, 03 Prompts y salidas estructuradas, 04 Function calling y tools, 05 Agentes, 06 MCP, 07 Embeddings y búsqueda semántica, 08 Agentic RAG, 09 Despliegue en Microsoft Foundry
- Clono el repositorio original solo para consultarlo. Mi código lo escribo en este repositorio.

## Configuración del curso original

- **Proveedor de IA:** GitHub Models (gratuito), con un token personal de GitHub.
- **Variables del `.env`:** `AI_API_KEY`, `AI_ENDPOINT`, `AI_MODEL` y el modelo de embeddings.
- **Modelos:** `gpt-5-mini` (chat) y `text-embedding-ada-002` (embeddings).
- **Dependencias (`requirements.txt`):** `langchain`, `langchain-core`, `langchain-openai`, `langchain-azure-ai[hosting]`, `langchain-mcp-adapters`, `azure-ai-projects`, `python-dotenv`.

## Cambios que hice

| Tema | Curso original | Mi configuración |
|---|---|---|
| Proveedor | GitHub Models | Microsoft Foundry (Azure for Students) |
| Credencial | Token de GitHub | Key del recurso de Foundry |
| Endpoint | `models.inference.ai.azure.com` | `https://<mi-recurso>.openai.azure.com/openai/v1/` |
| Modelo de chat | `gpt-5-mini` | `gpt-4.1-mini` |
| Embeddings | `text-embedding-ada-002` | `text-embedding-3-small` |
| Región | no aplica | East US 2 |

**Por qué cambié de proveedor:** GitHub Models fue retirado en julio de 2026, por lo que la opción gratuita del curso ya no funciona. Fuente: [GitHub Docs](https://docs.github.com/en/enterprise-cloud%40latest/billing/reference/costs-for-github-models).

## Pasos de la configuración

### 1. Entorno virtual
1. Crear el entorno: `python -m venv .venv`
2. Activarlo: `.\.venv\Scripts\Activate.ps1`
3. Desactivarlo: `deactivate`
4. Ver los paquetes instalados: `pip list`
5. Confirmar que pip usa el entorno: `pip -V` (la ruta debe incluir `.venv`)
6. Seleccionar el intérprete en VS Code: `Ctrl+Shift+P`, luego **Python: Select Interpreter** y elegir `.venv`.

### 2. Dependencias
`pip install -r requirements.txt` (con el entorno activo).

### 3. Microsoft Foundry
1. Crear el recurso de Foundry en el portal de Azure, con un grupo de recursos propio.
2. Elegir una región permitida por la suscripción (East US 2).
3. Desplegar `gpt-4.1-mini` y `text-embedding-3-small` desde el portal de Foundry.
4. Copiar el endpoint y la key del recurso.

### 4. Archivo `.env`
```
AI_API_KEY=<key de Foundry>
AI_ENDPOINT=https://<mi-recurso>.openai.azure.com/openai/v1/
AI_MODEL=gpt-4.1-mini
AI_EMBEDDING_MODEL=text-embedding-3-small
```
El archivo `.env.example` es la plantilla sin datos reales.

### 5. Prueba de conexión
`python scripts\test_setup.py` imprime "conexión exitosa".

## Errores que encontré

| Error | Causa | Solución |
|---|---|---|
| `No se pudo cargar el módulo ".venv"` | Creé el entorno como `venv` pero lo activaba como `.venv` | Usar el mismo nombre al crear, activar y en el `.gitignore` |
| Source Control mostraba 1K+ cambios | El `.gitignore` no ignoraba `.venv/` | Agregar `.venv/`, `.env`, `__pycache__/` y `*.pyc` |
| `pip -v` mostraba la ayuda | Con `v` minúscula es modo verbose | Usar `pip -V` con mayúscula |
| VS Code sugirió crear un entorno al instalar | No detectó un entorno activo | Verificar con `pip -V` que la ruta incluyera `.venv` |
| `Connection error` en la prueba | GitHub Models ya no existe | Cambiar a Microsoft Foundry |
| `RequestDisallowedByAzure` al crear el recurso | La suscripción de estudiante solo permite ciertas regiones | Elegir una región permitida (East US 2) |
| `gpt-5-mini` no se podía desplegar | No disponible para mi cuenta de estudiante | Usar `gpt-4.1-mini` |
| Source Control subió a 10K | Moví el `.gitignore` por error y Git dejó de ignorar archivos | `git restore .gitignore` |

## Buenas prácticas
- Nunca subo `.env` ni keys a GitHub.
- Un solo grupo de recursos en Azure, para poder borrarlo al terminar.
- Alertas de presupuesto en Azure para cuidar los créditos.
