# Marco de diferenciación: un modelo de la experiencia que se puede poner a prueba

[English](README.md)

**La experiencia podría depender de cómo se diferencia un cerebro: ni demasiado ordenado, ni demasiado aleatorio, y realmente en movimiento.** Este repositorio contiene un marco filosófico convertido en predicciones medibles, el código que las pone a prueba con datos abiertos de EEG y todos los resultados, incluidos los que fallaron.

> Estado al 6 de diciembre de 2026: dos partes del modelo tienen apoyo en cuatro conjuntos de datos independientes. La afirmación central **todavía no se ha probado**.

## De dónde viene

Esto no empezó en el cerebro. Empezó como una imagen general en la que información, espacio, tiempo y experiencia son aspectos de un solo principio, la **diferenciación**: la información es diferencia, el espacio es el campo de relaciones entre lo diferenciado, el tiempo es el flujo local de diferenciación y la experiencia es la diferenciación vista desde dentro. Convergen en ella ideas de la física, la teoría de la información, las ciencias de la complejidad, la neurociencia, la filosofía de la mente y una tradición contemplativa. Tras cuatro rondas de objeciones, una parte de esa imagen tomó forma medible, y el cerebro es el primer lugar donde se puede poner a prueba. Las afirmaciones más amplias sobre el espacio, el tiempo y la realidad siguen siendo filosóficas: estos datos no las ponen a prueba.

## La idea en una fórmula

```
X = K(ρ) × F
```

| Símbolo | Qué significa | Cómo se mide |
| --- | --- | --- |
| **X** | Intensidad de la experiencia: cuánta experiencia hay en un momento, qué tan rica y vívida es (no qué tan emotiva) | Solo de forma indirecta y ordinal: si la persona reporta una experiencia al despertar (sí / sin recuerdo / no) y cómo califica su percepción y pensamiento (0–10) |
| **F** | Tasa de diferenciación: cuántos estados nuevos produce el cerebro por segundo | Tasa de Lempel-Ziv del EEG, en bits/s |
| **ρ** | Posición entre el orden total (0) y el desorden total (1) | Entropía de permutación ponderada × (1 − sincronía global) |
| **K** | Coherencia integrada: una respuesta que es a la vez extendida y variada | Respuesta a un pulso de TMS: integración × diferenciación |

**Cómo se cuantifica X.** En teoría, X tiene las unidades de F: K no tiene unidades y va de 0 a 1, así que X = K · F es diferenciación coherente en bits por segundo. Si se divide por el techo energético, X / F_max, queda entre 0 y 1. En la práctica, la experiencia no se puede leer en el cerebro en esa escala. Lo que se puede medir es ordinal: si hubo experiencia y qué tan rica la califica la persona. Por eso las pruebas nunca comparan números crudos entre X y K · F. Preguntan si el orden se mantiene: en la misma persona, ¿son F, ρ y K mayores cuando hay experiencia o cuando es más rica? Por eso los análisis usan pruebas de rangos y correlaciones dentro de cada sujeto. Probar la forma multiplicativa exacta requerirá medición conjunta, que comprueba si una X ordinal es función monótona de K · F.

El modelo predice que la experiencia se apaga en **los dos** extremos: cuando el cerebro está demasiado ordenado, como en el sueño profundo o en la hipersincronía patológica, y cuando está demasiado desordenado. Es máxima en la zona media.

## Dónde está la evidencia

**En resumen:** dos de los ingredientes del modelo se comportan como se predijo en cuatro conjuntos de datos independientes. El tercero es prometedor, pero aún no se ha probado frente a la experiencia. La fórmula central no se ha probado, porque los datos que necesita todavía no existen en abierto.

- **F, la tasa de diferenciación: apoyada.** Baja de la vigilia al sueño profundo en todos los sujetos probados (42 de 42). Sube con ketamina (8 de 10), es algo mayor justo antes de que alguien reporte un sueño (28 de 39) y sigue la intensidad con que se calificó esa experiencia (r = 0,22).
- **ρ, la posición entre orden y desorden: apoyada.** Una predicción escrita antes de ver los datos se cumplió en 24 de 25 sujetos nuevos: mínima en el sueño profundo, con el sueño REM, cuando ocurren los sueños más vívidos, por encima. Sube con ketamina (10 de 10) y es mayor antes de los sueños reportados (25 de 39).
- **K, la coherencia integrada: prometedora.** En redes simuladas es baja si las partes están desconectadas o son idénticas, y alta si son modulares. Con ketamina se mantiene estable, como se predijo. Aún no se ha medido junto con reportes de experiencia.
- **X = K(ρ) · F, la afirmación central: sin probar.** Necesita estimulación cerebral (TMS-EEG) registrada junto con reportes de experiencia. Estamos buscando esos datos.
- **La U invertida: probada a medias.** El sueño desplaza ρ hacia el orden y la ketamina hacia el desorden, pero aún no hay datos de experiencia en el extremo desordenado.
- **La imagen general** (información, espacio, tiempo y la naturaleza de la realidad): filosófica. Estos datos no la ponen a prueba.

### En detalle

| Componente | Estado | Evidencia |
| --- | --- | --- |
| **F** | Apoyado | Vigilia > sueño profundo en 5 de 5 (Sleep-EDF) y 37 de 37 sujetos (HMC); sube con ketamina en 8 de 10; es mayor antes de los sueños reportados en 28 de 39 y sigue la intensidad calificada (r = 0,22) |
| **ρ** | Apoyado | Mínima en N3, con el REM por encima, en 24 de 25 sujetos nuevos (predicho de antemano); sube con ketamina en 10 de 10; es mayor antes de los sueños reportados en 25 de 39 |
| **K (perturbacional)** | Prometedor | Pasa un banco sintético (baja en redes desconectadas e idénticas, alta en modulares); no cambia con ketamina, como se predijo; aún sin relación probada con la experiencia |
| **X = K × F** | Sin probar | Requiere TMS-EEG registrado junto con reportes de experiencia |
| **U invertida** | Parcial | El sueño desplaza ρ hacia el orden y la ketamina hacia el desorden, pero no hay datos de experiencia en el extremo desordenado |
| **Modelo competidor I × F** | No descartado | Su resultado se invierte según el montaje de electrodos |
| **Pendiente espectral como ρ** | Descartada | Coloca el REM, la etapa de los sueños, en el extremo ordenado |

### Cautelas

- F replica en buena parte hallazgos conocidos sobre la complejidad de Lempel-Ziv en el sueño y la anestesia.
- F y ρ están muy correlacionadas (0,76 dentro de cada sujeto en los datos de sueños), así que todavía no se pueden separar.
- Los efectos frente a la experiencia reportada son pequeños: F es un 3,6% mayor antes de los despertares con experiencia.
- Las predicciones se fecharon en un documento con historial antes de analizar, no en un registro formal. Ver [`preregistro/`](preregistro/).

### Errores encontrados y corregidos

Documentados en detalle en [`docs/marco_es.md`](docs/marco_es.md):

1. Dos medidas espontáneas de K no llegaban a cero en el extremo ordenado.
2. Una normalización inestable hacía parecer más complejos a los canales independientes.
3. Se retiró una conclusión sobre I × F con 2 canales al probarla con 4.
4. Un recuento prerregistrado incluyó por un momento a dos sujetos que la regla excluía.
5. Los archivos de ketamina se ordenaron primero por fecha y no por número de registro, lo que mezcló las condiciones.

## Resultados principales

**Experiencia reportada en sueño N2** (DREAM, 39 sujetos, 287 despertares; la tabla junta todos los despertares, la figura promedia primero por persona):

| Tipo de despertar | F (bits/s) | ρ |
| --- | --- | --- |
| Sin experiencia (107) | 74,5 | 0,363 |
| Experiencia sin recuerdo (56) | 75,3 | 0,361 |
| Con experiencia (124) | 77,2 | 0,368 |

![](figuras/experiencia_es.png)

**Ketamina frente a vigilia** (TMS-EEG, 10 sujetos): K perturbacional 0,630 → 0,633 (sin cambio), F 109 → 114 bits/s, ρ 0,39 → 0,45.

![](figuras/ketamina_es.png)

**Etapas del sueño** (HMC, 25 sujetos nuevos, media de las medias por sujeto): ρ ordena vigilia 0,40 > N1 0,39 > REM 0,37 > N2 0,32 > N3 0,28.

![](figuras/sueno_es.png)

Banco sintético de K: baja si la red está desconectada o es uniforme, alta si es modular.

![](figuras/banco_k_es.png)

## Estructura del repositorio

```
src/          código de análisis (Python)
results/      resultados por época y por despertar (CSV)
preregistro/  predicciones fechadas y huellas del código congelado
figuras/      figuras (PNG y SVG), generadas con src/figuras.py
docs/         el marco completo y el registro de la investigación (marco_es.md, marco_en.md)
folletos/     folletos para público general y técnico (español e inglés)
data/         instrucciones para descargar cada conjunto (sin datos crudos)
```

## Cómo reproducirlo

```bash
pip install -r requirements.txt
python src/validar_rho.py              # comprobación sintética de ρ, sin datos
python src/pci_sintetico.py            # banco sintético de la K perturbacional
python src/simulacion_potencia.py      # simulación de potencia de la interacción K × F
HMC_CARPETA=data/hmc python src/analizar_hmc.py
python src/analizar_ketamina.py
python src/analizar_suenos.py
```

Las instrucciones de descarga y las licencias de cada conjunto están en [`data/README.md`](data/README.md).

## Siguientes pasos

1. **TMS-EEG con reportes de experiencia**, para probar K y la interacción K × F (unos 20 sujetos × 20 despertares). Hemos preguntado a grupos de investigación si existen esos datos.
2. **Registrar el plan del siguiente análisis** en OSF antes de correrlo.
3. **Separar F de ρ**, buscando despertares o estados en que se muevan en direcciones opuestas.
4. Datos de **sedación con propofol** con respuesta conductual.
5. Datos de **psicodélicos en dosis alta** con reportes, para el extremo desordenado de la curva.
6. **Un preprint breve** con lo confirmado, lo que falló y lo que sigue abierto.

## Créditos

Los autores, la fuente y la licencia de cada conjunto de datos están en [`data/README.md`](data/README.md). Las referencias científicas están en [`docs/marco_es.md`](docs/marco_es.md).

## Licencia

Código: MIT. Cada conjunto de datos mantiene su propia licencia (ver [`data/README.md`](data/README.md)).
