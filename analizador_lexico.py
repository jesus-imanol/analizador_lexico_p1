#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Analizador Léxico - Proyecto Final Práctica 1
Universidad Politécnica de Chiapas
Lenguajes y Autómatas - Cuatrimestre 7

Este programa funciona como la primera fase de un compilador (Scanner),
identificando y clasificando tokens válidos en un texto de entrada.
"""

import re
from typing import Dict, List, Tuple


class AnalizadorLexico:
    """
    Analizador Léxico que identifica tokens en un texto basado en:
    - Palabras clave (del diccionario)
    - Identificadores (patrón regex)
    - Errores léxicos (todo lo demás)
    """
    
    def __init__(self, archivo_diccionario: str):
        """
        Inicializa el analizador léxico cargando el diccionario de palabras clave.
        
        Args:
            archivo_diccionario: Ruta al archivo diccionario.txt
        """
        self.palabras_clave: Dict[str, str] = {}
        self.cargar_diccionario(archivo_diccionario)
        
        # Patrón para IDENTIFICADOR: letra minúscula seguida de letras minúsculas o dígitos
        # Expresión Regular: [a-z][a-z0-9]*
        self.patron_identificador = re.compile(r'^[a-z][a-z0-9]*$')
    
    def cargar_diccionario(self, archivo: str) -> None:
        """
        Lee el archivo diccionario.txt y almacena las palabras clave en un HashMap.
        
        Formato esperado del archivo:
        TIPO_TOKEN,lexema
        
        Args:
            archivo: Ruta al archivo diccionario.txt
        """
        try:
            with open(archivo, 'r', encoding='utf-8') as f:
                for linea in f:
                    linea = linea.strip()
                    if linea and ',' in linea:
                        tipo_token, lexema = linea.split(',', 1)
                        # HashMap: lexema -> tipo_token (O(1) para búsqueda)
                        self.palabras_clave[lexema] = tipo_token
            
            print(f"✓ Diccionario cargado: {len(self.palabras_clave)} palabras clave")
        except FileNotFoundError:
            print(f"✗ Error: No se encontró el archivo '{archivo}'")
            raise
        except Exception as e:
            print(f"✗ Error al cargar diccionario: {e}")
            raise
    
    def identificar_token(self, lexema: str) -> str:
        """
        Identifica el tipo de token para un lexema dado.
        
        Proceso de identificación:
        1. Verificar si es palabra clave (búsqueda en HashMap - O(1))
        2. Verificar si es identificador válido (regex)
        3. Si no cumple ninguno, es ERROR_LEXICO
        
        Args:
            lexema: La palabra/cadena a analizar
            
        Returns:
            El tipo de token identificado
        """
        # Paso A: ¿Es una palabra clave?
        if lexema in self.palabras_clave:
            return self.palabras_clave[lexema]
        
        # Paso B: ¿Es un identificador válido?
        if self.patron_identificador.match(lexema):
            return "IDENTIFICADOR"
        
        # Paso C: Error léxico
        return "ERROR_LEXICO"
    
    def analizar_texto(self, archivo_entrada: str) -> List[Tuple[str, str]]:
        """
        Analiza el texto de entrada y genera la lista de tokens.
        
        Args:
            archivo_entrada: Ruta al archivo texto_entrada.txt
            
        Returns:
            Lista de tuplas (tipo_token, lexema)
        """
        tokens = []
        
        try:
            with open(archivo_entrada, 'r', encoding='utf-8') as f:
                contenido = f.read()
            
            # Dividir el texto en palabras (lexemas)
            lexemas = contenido.split()
            
            print(f"\n⚙ Analizando {len(lexemas)} lexemas...\n")
            
            # Procesar cada lexema
            for lexema in lexemas:
                tipo_token = self.identificar_token(lexema)
                tokens.append((tipo_token, lexema))
                print(f"  {tipo_token:20} → {lexema}")
            
            return tokens
            
        except FileNotFoundError:
            print(f"✗ Error: No se encontró el archivo '{archivo_entrada}'")
            raise
        except Exception as e:
            print(f"✗ Error al analizar texto: {e}")
            raise
    
    def generar_salida(self, tokens: List[Tuple[str, str]], archivo_salida: str) -> None:
        """
        Genera el archivo de salida con los tokens identificados.
        
        Args:
            tokens: Lista de tuplas (tipo_token, lexema)
            archivo_salida: Ruta al archivo tokens_salida.txt
        """
        try:
            with open(archivo_salida, 'w', encoding='utf-8') as f:
                # Escribir encabezado
                f.write("TOKEN,LEXEMA\n")
                f.write("-" * 40 + "\n")
                
                # Escribir cada token
                for tipo_token, lexema in tokens:
                    f.write(f"{tipo_token},{lexema}\n")
            
            print(f"\n✓ Archivo de salida generado: {archivo_salida}")
            print(f"✓ Total de tokens: {len(tokens)}")
            
        except Exception as e:
            print(f"✗ Error al generar salida: {e}")
            raise


def main():
    """
    Función principal del programa.
    """
    print("=" * 60)
    print("ANALIZADOR LÉXICO - PROYECTO FINAL PRÁCTICA 1")
    print("Universidad Politécnica de Chiapas")
    print("=" * 60)
    
    # Archivos de entrada y salida
    archivo_diccionario = "diccionario.txt"
    archivo_entrada = "texto_entrada.txt"
    archivo_salida = "tokens_salida.txt"
    
    try:
        # Crear instancia del analizador
        analizador = AnalizadorLexico(archivo_diccionario)
        
        # Analizar el texto de entrada
        tokens = analizador.analizar_texto(archivo_entrada)
        
        # Generar archivo de salida
        analizador.generar_salida(tokens, archivo_salida)
        
        print("\n" + "=" * 60)
        print("ANÁLISIS COMPLETADO EXITOSAMENTE")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n✗ Error fatal: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
