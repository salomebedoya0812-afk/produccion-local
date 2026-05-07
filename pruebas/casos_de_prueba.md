# Casos de prueba del proyecto

Los casos de prueba permiten verificar si el programa funciona correctamente.

## Caso de prueba 1: produccion normal

### Datos de entrada

Cantidad de dias: 3

| Dia | Leche | Maiz |
|---|---:|---:|
| 1 | 10 | 30 |
| 2 | 8 | 20 |
| 3 | 6 | 15 |

### Resultado esperado

- Total leche: 24
- Promedio leche: 8
- Total maiz: 65
- Promedio maiz: 21.666...
- Leche adecuada o en limite.
- Maiz adecuado.

### Resultado obtenido por el estudiante

Dias registrados: 3
Total de leche: 24.0 litros
Promedio diario de leche: 8.0 litros
Total de maiz: 65.0 kilos
Promedio diario de maiz: 21.666666666666668 kilos

Alertas:
- La produccion promedio de leche es adecuada.
- La produccion promedio de maiz es adecuada.


### La prueba fue correcta?

- [X] Si
- [ ] No

---

## Caso de prueba 2: produccion baja

### Datos de entrada

Cantidad de dias: 2

| Dia | Leche | Maiz |
|---|---:|---:|
| 1 | 4 | 10 |
| 2 | 5 | 15 |

### Resultado esperado

- Total leche: 9
- Promedio leche: 4.5
- Total maiz: 25
- Promedio maiz: 12.5
- Debe mostrar alerta de baja produccion de leche.
- Debe mostrar alerta de baja produccion de maiz.

### Resultado obtenido por el estudiante

Dias registrados: 2
Total de leche: 9.0 litros
Promedio diario de leche: 4.5 litros
Total de maiz: 25.0 kilos
Promedio diario de maiz: 12.5 kilos

Alertas:
- Alerta: la produccion promedio de leche es baja.
- Alerta: la produccion promedio de maiz es baja.

### La prueba fue correcta?

- [X] Si
- [ ] No

---

## Caso de prueba 3: dato negativo

### Datos de entrada

Cantidad de dias: 1

Ingresar un valor negativo, por ejemplo:

```text
Leche: -5
```

### Resultado esperado

El programa debe mostrar un mensaje de error y pedir el dato nuevamente.

### Resultado obtenido por el estudiante

Dia 1
Ingrese litros de leche producidos: -5
Error: el valor no puede ser negativo. Intente de nuevo.
Ingrese litros de leche producidos: 

### La prueba fue correcta?

- [X] Si
- [ ] No

---

## Caso de prueba 4: texto en lugar de numero

### Datos de entrada

Cuando el programa pida un numero, escribir texto:

```text
Leche: abc
```

### Resultado esperado

El programa debe mostrar un mensaje de error y pedir nuevamente el dato.

### Resultado obtenido por el estudiante

Ingrese la cantidad de dias a registrar: abc
Error: debe ingresar un numero valido. Intente de nuevo.

Ingrese la cantidad de dias a registrar: 

### La prueba fue correcta?

- [X] Si
- [ ] No

---

## Conclusiones de las pruebas

Escribe que aprendiste al probar el programa:

RESPUESTA: Al realizar los casos de prueba aprendí que probar un programa con diferentes escenarios permite confirmar que el código funciona correctamente y que cumple con lo que se espera. También comprobé que la validación de datos es muy importante, porque evita que el programa se caiga cuando el usuario ingresa valores negativos o texto en lugar de números. Además, entendí que las alertas son útiles para identificar rápidamente si la producción es baja, lo cual hace que el programa sea más práctico y aplicable en una finca o entorno rural.
