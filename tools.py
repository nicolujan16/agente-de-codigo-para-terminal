from openai.types.chat import ChatCompletionToolParam

def leer_archivo(ruta: str) -> str:
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error al leer el archivo: {e}"

def editar_archivo(ruta: str, texto_viejo: str, texto_nuevo: str) -> str:
    # 1. Leer el archivo actual.
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            contenido = f.read()
    except Exception as e:
        return f"Error al leer el archivo: {e}"
    
    # 2. Verificar que el texto viejo aparezca exactamente una vez.
    apariciones = contenido.count(texto_viejo)
    
    if apariciones == 0:
        return "Error: texto_viejo no aparece en el archivo. Leé el archivo de nuevo y copiá el texto exacto"
    if apariciones > 1:
        return f"Error: texto_viejo aparece {apariciones} veces. Incluí más líneas al rededor para que sea único y se pueda identificar."
    
    # 3. Mostrar el cambio y pedir confirmación
    print(f"\n Cambio propuesto en {ruta}: ")
    print(" --- antes ---")
    print(texto_viejo)
    print(" --- despues ---")
    print(texto_nuevo)
    confirmacion = input("\n ¿Aplicar este cambio? (s/n): ")
    
    if confirmacion.strip().lower() != "s":
        return "El usuario rechazó el cambio. No se modificó el archivo."
    
    # 4. Reemplazar y guardar
    nuevo_contenido = contenido.replace(texto_viejo, texto_nuevo)
    
    try:
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(nuevo_contenido)
    except Exception as e: 
        return f"Error al escribir el archivo: {e}"
    
    return f"Archivo {ruta} modificado correctamente."

funciones_disponibles = {
    "leer_archivo": leer_archivo,
    "editar_archivo": editar_archivo
}

tools_list: list[ChatCompletionToolParam] = [
    {
        "type": "function",
        "function": {
            "name": "leer_archivo",
            "description": "Lee un archivo de texto del proyecto y devuelve su contenido",
            "parameters": {
                "type": "object",
                "properties": {
                    "ruta": {
                        "type": "string",
                        "description": "Ruta del archivo, relativa a la carpeta del proyecto."
                    }
                },
                "required": ["ruta"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "editar_archivo",
            "description": (
                "Modifica un archivo existente reemplazando un fragmento de texto por otro. "
                "Antes de usarla, leé el archivo con leer_archivo para copiar el texto exacto. "
                "texto_viejo debe aparecer una sola vez en el archivo; si no es único, "
                "incluí las líneas de alrededor. El usuario confirma cada cambio."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "ruta": {
                        "type": "string",
                        "description": "Ruta del archivo, relativa a la carpeta del proyecto."
                    },
                    "texto_viejo": {
                        "type": "string",
                        "description": "Fragmento exacto a reemplazar, con los mismos espacios, indentación y saltos de línea que en el archivo."
                    },
                    "texto_nuevo": {
                        "type": "string",
                        "description": "Texto que reemplaza a texto_viejo."
                    }
                },
                "required": ["ruta", "texto_viejo", "texto_nuevo"]
            }
        }
    }
]