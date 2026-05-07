# Guia paso a paso del artefacto Semana 8

## Objetivo de la actividad

Crear, abrir, ejecutar, probar y mejorar una mini-solucion en el entorno de programacion Visual Studio Code.

El estudiante debe demostrar que sabe:

- Abrir una carpeta de proyecto.
- Navegar por paneles y archivos.
- Identificar menus del IDE.
- Ejecutar comandos desde la terminal.
- Ejecutar un programa.
- Verificar resultados.
- Ajustar procedimientos si aparecen errores.
- Documentar el proceso.

---

## Paso 1. Descargar y descomprimir el proyecto

1. Descarga el archivo ZIP entregado por el docente.
2. Haz clic derecho sobre el ZIP.
3. Selecciona **Extraer todo** o **Descomprimir**.
4. Verifica que aparezca la carpeta `artefacto_semana_8_vscode`.

NO FUE NECESARIO DESCOMPRIMIR EL ARCHIVO PARA ABRIR EL PROGRAMA

---

## Paso 2. Abrir el proyecto en Visual Studio Code

1. Abre Visual Studio Code.
2. Ve al menu **Archivo**.
3. Selecciona **Abrir carpeta**.
4. Busca la carpeta `artefacto_semana_8_vscode`.
5. Haz clic en **Seleccionar carpeta**.

Nombre evidencia: Programa_abierto.png

---

## Paso 3. Reconocer la organizacion de archivos

En el panel izquierdo, identifica estas carpetas:

- `src`: contiene el codigo fuente.
- `docs`: contiene documentos de guia, explicacion y bitacora.
- `pruebas`: contiene casos de prueba.
- `evidencias`: carpeta para guardar capturas.
- `.vscode`: contiene configuracion del entorno.

Pregunta de reflexion:

¿Por que es importante organizar un proyecto en carpetas?

RESPUESTA: Es importante porque permite mantener los archivos ordenados y fáciles de encontrar, evitando confusiones cuando el prroyecto crece. Ademeás, ayuda a separar el código fuente, la documentación y las evidencias, lo que mejora la claridad. También facilita la corrección de errores, el mantenimiento del programa y la entrega del proyecto de forma más profesional.
---

## Paso 4. Abrir el archivo principal

1. En el panel izquierdo, abre la carpeta `src`.
2. Haz clic en `produccion_rural.py`.
3. Lee los comentarios iniciales del programa.
4. Identifica las funciones principales.

Nombre evidencia: Evidencia_paso4.png

---

## Paso 5. Guardar el archivo

Antes de ejecutar, usa el atajo:

```text
Ctrl + S
```

Este atajo guarda los cambios del archivo.

---

## Paso 6. Abrir la terminal

Puedes abrir la terminal de dos formas:

Forma 1:

1. Ve al menu **Terminal**.
2. Selecciona **Nueva terminal**.

Forma 2:

Usa el atajo:

```text
Ctrl + `
```

En algunos teclados tambien puede aparecer como:

```text
Ctrl + Ñ
```

---

## Paso 7. Ejecutar el programa

En la terminal, escribe:

```bash
python src/produccion_rural.py
```

Si no funciona, intenta:

```bash
python3 src/produccion_rural.py
```

Evidencia sugerida: captura de la terminal con el programa ejecutandose.

---

## Paso 8. Ingresar datos de prueba

Ejemplo de prueba:

```text
Cantidad de dias: 3
Dia 1 leche: 10
Dia 1 maiz: 30
Dia 2 leche: 8
Dia 2 maiz: 20
Dia 3 leche: 6
Dia 3 maiz: 15
```

Resultado esperado:

```text
Total leche: 24 litros
Promedio leche: 8 litros
Total maiz: 65 kilos
Promedio maiz: 21.666...
```

---

## Paso 9. Verificar resultados

Despues de ejecutar, compara:

- Lo que ingresaste.
- Lo que esperabas obtener.
- Lo que mostro el programa.

Si el resultado coincide, registra la prueba como correcta.

Si el resultado no coincide, revisa:

- Si escribiste bien los datos.
- Si el programa esta guardado.
- Si ejecutaste el archivo correcto.
- Si hay un error de formula o de logica.

---

## Paso 10. Completar la bitacora

Abre el archivo:

```text
docs/bitacora_estudiante.md
```

Completa:

- Nombre del estudiante o equipo.
- Fecha.
- Pasos realizados.
- Comandos usados.
- Errores encontrados.
- Soluciones aplicadas.
- Resultado final.
- Reflexion.

---

## Paso 11. Completar casos de prueba

Abre el archivo:

```text
pruebas/casos_de_prueba.md
```

Registra al menos tres pruebas:

1. Caso normal.
2. Caso con produccion baja.
3. Caso con dato no valido o negativo.

---

## Paso 12. Mejorar el programa

El proyecto ya funciona, pero esta pensado para que el estudiante lo mejore.

Opciones de mejora:

- Agregar otro producto, como yuca, huevos o cafe.
- Guardar el reporte en un archivo `.txt`.
- Crear un menu de opciones.
- Mostrar el dia con mayor produccion.
- Mostrar el dia con menor produccion.
- Cambiar los valores de alerta.
- Mejorar los mensajes para el usuario.

---

## Paso 13. Guardar evidencias

Guarda capturas en:

```text
evidencias/capturas/
```

Capturas minimas recomendadas:

1. Proyecto abierto en VS Code.
2. Codigo fuente abierto.
3. Terminal con ejecucion correcta.
4. Resultado final.
5. Mejora realizada o prueba adicional.

---

## Paso 14. Entrega final

Entrega en Moodle:

- La carpeta del proyecto comprimida en ZIP.
- README completo.
- Bitacora diligenciada.
- Casos de prueba diligenciados.
- Capturas dentro de la carpeta de evidencias.
