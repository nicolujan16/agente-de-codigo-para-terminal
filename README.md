# Agente de código

Asistente de código personal para la terminal, programado desde cero con Python y sin frameworks de agentes. Está inspirado en Claude Code: le pedís algo en lenguaje natural y el modelo lee y edita los archivos de tu proyecto usando herramientas.

Es un proyecto de aprendizaje: la idea es ver cómo funciona un agente por dentro, con poco código y fácil de leer.

## Qué hace

- **Conversa en la terminal** y mantiene el contexto mientras dura la sesión.
- **Lee archivos** para responder preguntas sobre el código.
- **Edita archivos** reemplazando fragmentos exactos de texto.
- **Pide confirmación antes de cada edición**, mostrando el antes y el después.
- **Encadena herramientas**: puede hacer varias llamadas seguidas hasta terminar la tarea.
- **Reintenta solo** cada 5 segundos si el modelo está saturado.

## Requisitos

- Python 3.13 o superior
- [uv](https://docs.astral.sh/uv/)
- Una API key de [OpenRouter](https://openrouter.ai/)

## Instalación

1. Cloná el repositorio y entrá a la carpeta:

   ```bash
   git clone <url-del-repositorio>
   cd <carpeta-del-repositorio>
   ```

2. Instalá las dependencias:

   ```bash
   uv sync
   ```

3. Creá un archivo `.env` en la raíz del proyecto con tu API key:

   ```env
   OPENROUTER_API_KEY=tu_api_key
   ```

   El archivo `.env` está en `.gitignore`. No lo subas al repositorio.

## Uso

```bash
uv run agente
```

Escribí tu pedido cuando aparezca `Mensaje:`. Para salir, presioná `Ctrl+C`.

Ejemplo ilustrativo de una sesión:

```text
Mensaje: En saludo.py, cambiá "Hola" por "Buenas"

 🔧leer_archivo({'ruta': 'saludo.py'})

 🔧editar_archivo({'ruta': 'saludo.py', 'texto_viejo': 'print("Hola")', 'texto_nuevo': 'print("Buenas")'})

 Cambio propuesto en saludo.py:
 --- antes ---
print("Hola")
 --- despues ---
print("Buenas")

 ¿Aplicar este cambio? (s/n): s

  Listo, cambié el saludo en saludo.py.
```

Las rutas relativas se resuelven desde la carpeta donde ejecutás el comando.

## Cómo funciona

```mermaid
flowchart TD
    A[Mensaje del usuario] --> B[Enviar historial y herramientas al modelo]
    B --> C{¿Pide usar herramientas?}
    C -- Sí --> D[Ejecutar las herramientas]
    D --> E[Agregar los resultados al historial]
    E --> B
    C -- No --> F[Mostrar la respuesta]
    F --> A
```

El modelo no toca los archivos directamente: pide una herramienta con sus argumentos, el programa la ejecuta y le devuelve el resultado. El ciclo se repite hasta que el modelo responde sin pedir más herramientas.

### Herramientas

| Herramienta | Qué hace | Parámetros |
| --- | --- | --- |
| `leer_archivo` | Devuelve el contenido de un archivo de texto | `ruta` |
| `editar_archivo` | Reemplaza un fragmento de un archivo existente, previa confirmación | `ruta`, `texto_viejo`, `texto_nuevo` |

`editar_archivo` exige que `texto_viejo` aparezca exactamente una vez. Si no aparece o está repetido, devuelve un error para que el modelo corrija el pedido.

## Estructura

```text
.
├── main.py           # Prompt del sistema, cliente de la API y ciclo del agente
├── tools.py          # Herramientas y sus definiciones para el modelo
├── pyproject.toml    # Dependencias y comando `agente`
└── uv.lock           # Versiones exactas de las dependencias
```

## Personalización

### Cambiar el modelo

Modificá el parámetro `model` en `main.py`. Podés usar cualquier modelo de OpenRouter que soporte llamadas a herramientas (*tool calling*).

### Agregar una herramienta

En `tools.py`:

1. Escribí una función que devuelva un `str`.
2. Registrala en `funciones_disponibles`.
3. Agregá su definición en `tools_list`, con el mismo nombre y los mismos parámetros.

## Limitaciones y seguridad

- **No ejecuta comandos, no busca en el proyecto ni crea archivos.** Por ahora solo lee y edita archivos existentes.
- **No restringe las rutas.** Puede leer cualquier archivo al que tu usuario tenga acceso, incluso fuera del proyecto, y no pide confirmación para leer.
- **El contenido leído se envía a OpenRouter** y al proveedor del modelo. Evitá usarlo con archivos que tengan claves o datos sensibles, como `.env`.
- **El historial no se guarda.** Se pierde al cerrar el programa, y en sesiones largas puede superar el límite de contexto del modelo.

## Tecnologías

- [Python](https://www.python.org/)
- [SDK de OpenAI para Python](https://github.com/openai/openai-python), apuntando a la API de OpenRouter
- [python-dotenv](https://github.com/theskumar/python-dotenv)
- [uv](https://docs.astral.sh/uv/)
