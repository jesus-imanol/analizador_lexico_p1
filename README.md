# Analizador Léxico - Proyecto Final Práctica 1

## Descripción
Este proyecto implementa un analizador léxico (scanner) para la materia de Lenguajes y Autómatas de la Universidad Politécnica de Chiapas.

## Autor
- Universidad Politécnica de Chiapas
- UP Chiapas – IDS
- Cuatrimestre 7
- Materia: Lenguajes y Autómatas

## Características
- **Reconocimiento de Palabras Clave**: Utiliza un HashMap para búsqueda eficiente O(1)
- **Identificación de Identificadores**: Usa expresiones regulares `[a-z][a-z0-9]*`
- **Detección de Errores Léxicos**: Identifica tokens inválidos

## Archivos del Proyecto

### Archivos de Entrada
- **diccionario.txt**: Base de datos con 8 palabras clave válidas
- **texto_entrada.txt**: Texto a analizar

### Archivos de Salida
- **tokens_salida.txt**: Resultado del análisis léxico con tokens identificados

### Código Fuente
- **analizador_lexico.py**: Programa principal del analizador

## Palabras Clave Reconocidas
- `si` (KW_SI)
- `sino` (KW_SINO)
- `mientras` (KW_MIENTRAS)
- `repite` (KW_REPITE)
- `hasta` (KW_HASTA)
- `inicio` (KW_INICIO)
- `fin` (KW_FIN)
- `imprimir` (KW_IMPRIMIR)

## Patrón de Identificadores
**Expresión Regular**: `[a-z][a-z0-9]*`

Un identificador válido debe:
- Comenzar con una letra minúscula
- Seguido de cero o más letras minúsculas o dígitos

### Ejemplos Válidos
- `contador`
- `diez`
- `saludo`
- `var1`
- `x2y3`

### Ejemplos Inválidos
- `es_mayor` (contiene guión bajo)
- `Que` (comienza con mayúscula)
- `123abc` (comienza con número)

## Uso

### Requisitos
- Python 3.6 o superior
- **No requiere dependencias externas** (solo biblioteca estándar de Python)

### Ejecución
```cmd
python analizador_lexico.py
```

### Proceso de Análisis
1. **Carga del Diccionario**: Lee `diccionario.txt` y almacena palabras clave en un HashMap
2. **Lectura del Texto**: Lee `texto_entrada.txt` y divide en lexemas
3. **Identificación de Tokens**: Para cada lexema:
   - Verifica si es palabra clave (búsqueda en HashMap)
   - Verifica si cumple patrón de identificador
   - Si no cumple ninguno, lo marca como ERROR_LEXICO
4. **Generación de Salida**: Escribe `tokens_salida.txt` con resultados

## Ejemplo de Ejecución

### Entrada (texto_entrada.txt)
```
si contador es_mayor Que diez inicio mientras repite imprimir saludo hasta contador fin
```

### Salida (tokens_salida.txt)
```
TOKEN,LEXEMA
----------------------------------------
KW_SI,si
IDENTIFICADOR,contador
ERROR_LEXICO,es_mayor
ERROR_LEXICO,Que
IDENTIFICADOR,diez
KW_INICIO,inicio
KW_MIENTRAS,mientras
KW_REPITE,repite
KW_IMPRIMIR,imprimir
IDENTIFICADOR,saludo
KW_HASTA,hasta
IDENTIFICADOR,contador
KW_FIN,fin
```

## Estructura del Código

### Clase `AnalizadorLexico`
Implementa el analizador léxico con los siguientes métodos:

- `__init__(archivo_diccionario)`: Inicializa el analizador y carga el diccionario
- `cargar_diccionario(archivo)`: Lee y almacena palabras clave en HashMap
- `identificar_token(lexema)`: Clasifica un lexema como palabra clave, identificador o error
- `analizar_texto(archivo_entrada)`: Procesa el texto y genera lista de tokens
- `generar_salida(tokens, archivo_salida)`: Escribe resultados en archivo

## Justificación Técnica

### ¿Por qué HashMap (Diccionario)?
- **Eficiencia**: Búsqueda en tiempo constante O(1)
- **Simplicidad**: API clara y fácil de usar
- **Escalabilidad**: Rendimiento óptimo incluso con muchas palabras clave

### Simulación del Autómata Finito
El programa simula un DFA (Autómata Finito Determinista) mediante:
1. **HashMap para palabras clave**: Representa las transiciones del autómata tipo trie
2. **Expresión regular para identificadores**: Implementa el autómata para el patrón `[a-z][a-z0-9]*`
3. **Estado de error**: Todo lexema que no cumple las reglas anteriores

## Conceptos de Teoría de Autómatas

### Lenguaje Regular
El conjunto de palabras clave forma un lenguaje regular que puede ser reconocido por un DFA.

### DFA (Autómata Finito Determinista)
El programa implementa un DFA estructurado como árbol de prefijos (trie) para reconocer eficientemente las 8 palabras clave.

### Expresión Regular
La expresión `[a-z][a-z0-9]*` define el lenguaje de identificadores válidos.

## Extensiones Posibles
- Soporte para más tipos de tokens (números, operadores, etc.)
- Manejo de comentarios y espacios en blanco
- Detección de errores con sugerencias de corrección
- Análisis de múltiples archivos

## Fecha de Entrega
5 de diciembre de 2025

---
**Universidad Politécnica de Chiapas**  
*IDS - Cuatrimestre 7*
