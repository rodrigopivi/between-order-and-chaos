# Marco de diferenciación: un modelo de la experiencia que se puede poner a prueba

[English](README.md)

[![Lean proofs](https://github.com/rodrigopivi/between-order-and-chaos/actions/workflows/lean.yml/badge.svg)](https://github.com/rodrigopivi/between-order-and-chaos/actions/workflows/lean.yml)

**La experiencia podría depender de cómo se diferencia un cerebro: ni demasiado ordenado, ni demasiado aleatorio, y realmente en movimiento.** Este repositorio contiene un marco filosófico convertido en predicciones medibles, el código que las pone a prueba con datos abiertos de EEG y todos los resultados, incluidos los que fallaron.

> Estado al 7 de diciembre de 2026: lo observado hasta ahora coincide con hallazgos conocidos sobre la complejidad de la señal cerebral, y al controlar los cambios espectrales conocidos, F y ρ ya no separan los estados probados. Ninguna predicción propia del marco se ha probado todavía.

## De dónde viene

Esto no empezó en el cerebro. Empezó como una imagen general en la que información, espacio, tiempo y experiencia son aspectos de un solo principio, la **diferenciación**: la información es diferencia, el espacio es el campo de relaciones entre lo diferenciado, el tiempo es el flujo local de diferenciación y la experiencia es la diferenciación vista desde dentro. Convergen en ella ideas de la física, la teoría de la información, las ciencias de la complejidad, la neurociencia, la filosofía de la mente y una tradición contemplativa. Tras cuatro rondas de objeciones, una parte de esa imagen tomó forma medible, y el cerebro es el primer lugar donde se puede poner a prueba. Las afirmaciones más amplias sobre el espacio, el tiempo y la realidad siguen siendo filosóficas: estos datos no las ponen a prueba.

## La idea en una fórmula

```
X = K(ρ) × F
```

| Símbolo | Qué significa | Cómo se mide |
| --- | --- | --- |
| **X** | Intensidad de la experiencia: cuánta diferenciación se vive en un momento dado, es decir, cuántas distinciones contiene lo que se experimenta. No se refiere a su carga emocional | Solo de forma indirecta y ordinal: si la persona reporta una experiencia al despertar (sí / sin recuerdo / no) y cómo califica su percepción y pensamiento (0–10) |
| **F** | Tasa de diferenciación: cuántos estados nuevos produce el cerebro por segundo | Tasa de Lempel-Ziv del EEG, en bits/s |
| **ρ** | Posición entre el orden total (0) y el desorden total (1) | Entropía de permutación ponderada × (1 − sincronía global) |
| **K** | Coherencia integrada: una respuesta que es a la vez extendida y variada | Respuesta a un pulso de TMS: integración × diferenciación |

**Cómo se cuantifica X.** En teoría, X tiene las unidades de F: K no tiene unidades y va de 0 a 1, así que X = K · F es diferenciación coherente en bits por segundo. Si se divide por el techo energético, X / F_max, queda entre 0 y 1. En la práctica, la experiencia no se puede leer en el cerebro en esa escala. Lo que se puede medir es ordinal: si hubo experiencia y qué tan intensa la califica la persona. Por eso las pruebas nunca comparan números crudos entre X y K · F. Preguntan si el orden se mantiene: en la misma persona, ¿son F, ρ y K mayores cuando hay experiencia o cuando es más intensa? Por eso los análisis usan pruebas de rangos y correlaciones dentro de cada sujeto. Probar la forma multiplicativa exacta requerirá medición conjunta, que comprueba si una X ordinal es función monótona de K · F.

El modelo predice que la experiencia se apaga en **los dos** extremos: cuando el cerebro está demasiado ordenado, como en el sueño profundo o en la hipersincronía patológica, y cuando está demasiado desordenado. Es máxima en la zona media.

**Sobre la notación K(ρ).** K se mide por separado, a partir de la respuesta del cerebro a un pulso de TMS; no se calcula a partir de ρ. Escribir K(ρ) expresa el supuesto del marco de que la coherencia depende de la posición entre orden y desorden, y esa dependencia todavía no se ha probado.

## Pruebas formales

El núcleo matemático del modelo se comprueba por computadora con [Lean 4](https://lean-lang.org), en [`formal/`](formal/). Está probado que la complejidad C = H · D vale cero en el orden total y en el desorden total y es positiva entre ambos; que toda K(ρ) continua que se anula en los extremos tiene su pico estrictamente dentro; y que X = K · F es cero exactamente cuando lo es alguno de sus factores, crece con cada uno y no supera un techo energético tomado como supuesto. Lean no puede probar que la experiencia sea diferenciación, que es un supuesto, ni que los cerebros sigan el modelo, que se prueba con datos. Estas pruebas son sencillas: muestran que la fórmula es coherente por dentro, no que sea verdadera.

## Dónde está la evidencia

**En resumen:** lo confirmado hasta ahora es consistente con lo que ya se sabía: la complejidad de la señal cerebral es mayor cuando hay más experiencia. Ninguna de las predicciones propias de este marco se ha probado todavía: el producto K × F, la U invertida y que K sea necesaria. Y al incluir en el modelo la potencia de ondas lentas, el exponente 1/f y la actividad muscular, ni F ni ρ predicen ya los reportes de sueños. Una revisión externa (resumida abajo) lo señaló, y las etiquetas siguen esa revisión.

- **F, la tasa de diferenciación: consistente con la literatura previa.** Baja de la vigilia al sueño profundo en todos los sujetos probados (42 de 42) y sube con ketamina (8 de 10), como ya mostraban los estudios con Lempel-Ziv. Antes de los sueños reportados es mayor en 28 de 39 sujetos, pero el resultado es frágil: con solo los sujetos que tienen al menos dos despertares de cada tipo baja a 18 de 27 (p = 0,058), y su relación con la intensidad calificada no es significativa al probarla entre sujetos (r media = 0,22, p ≈ 0,10). Con la potencia de ondas lentas (delta), el exponente 1/f y un índice muscular en el modelo, ya no predice los reportes (p unilateral = 0,65): dentro de cada sujeto, F se correlaciona −0,83 con la potencia delta y −0,73 con el exponente, así que en estos datos no se distingue de esos efectos espectrales ya conocidos. Con ketamina, el aumento de F y ρ también desaparece al incluir los cambios espectrales: la potencia de alta frecuencia sube en 10 de 10 personas y el exponente 1/f se aplana en 9 de 10, y con ellos como covariables el efecto de la ketamina sobre F y ρ cambia de signo. En estos registros no se puede saber si ese cambio espectral es actividad muscular o neural. Una segunda prueba con sustitutos de fases aleatorizadas, que conservan exactamente el espectro, lo confirma: reproducen casi todos los cambios de F y ρ ([`src/sustitutos.py`](src/sustitutos.py), [`results/sustitutos_pruebas.csv`](results/sustitutos_pruebas.csv)). El único indicio de diferenciación más allá del espectro estaba en el sueño N2 (24 de 39 sujetos, p = 0,036, no significativo tras la corrección). Una réplica planificada antes de descargar dos conjuntos nuevos de DREAM (33 personas) falló: ni F más allá del espectro (p = 0,32) ni F bruta (p = 0,65) fueron mayores antes de los reportes de experiencia ([`src/replica_sustitutos.py`](src/replica_sustitutos.py), [`results/replica_sustitutos_pruebas.csv`](results/replica_sustitutos_pruebas.csv)).
- **ρ, la posición entre orden y desorden: consistente con la literatura previa.** Una predicción escrita antes de ver los datos se cumplió en 24 de 25 sujetos nuevos (mínima en el sueño profundo, con el REM por encima), pero casi cualquier medida de entropía da ese orden. Sube con ketamina (10 de 10) y es mayor antes de los sueños reportados (25 de 39; 19 de 27 en el subconjunto estricto, p = 0,016). ρ y F están muy correlacionadas, y no se ha mostrado que ρ mida algo que F no mida. Con las mismas covariables, ρ tampoco predice ya los reportes (p unilateral = 0,28; 0,57 tras la corrección de Holm).
- **K, la coherencia integrada: una réplica.** En redes simuladas se comporta como debe. Con ketamina se mantiene estable, lo que replica lo que los autores de los datos ya reportaron con PCI: nuestra K es en esencia PCI calculado sobre canales de superficie.
- **X = K(ρ) · F, la afirmación central: sin probar.** Necesita estimulación cerebral (TMS-EEG) registrada junto con reportes de experiencia.
- **La U invertida: todavía no falsable.** El marco no ha dicho dónde está el pico en ρ, así que cualquier resultado podría encajar. El próximo plan dice de qué lado del pico se espera que esté la vigilia, según la evidencia publicada, para que los datos lo confirmen o lo corrijan.
- **La imagen general** (información, espacio, tiempo y la naturaleza de la realidad): filosófica. Estos datos no la ponen a prueba.

### En detalle

| Componente | Estado | Evidencia |
| --- | --- | --- |
| **F** | Consistente con la literatura previa | Vigilia > sueño profundo en 5 de 5 (Sleep-EDF) y 37 de 37 sujetos (HMC); sube con ketamina en 8 de 10 (pero no al controlar la potencia de alta frecuencia y el exponente 1/f); mayor antes de los sueños reportados en 28 de 39 (18 de 27 con ≥ 2 despertares de cada tipo, p = 0,058), sin réplica en 33 personas nuevas (15 de 33); relación con la intensidad no significativa entre sujetos; no predice los reportes al controlar la potencia delta, el exponente 1/f y la actividad muscular (p = 0,65) |
| **ρ** | Consistente con la literatura previa | Mínima en N3, con el REM por encima, en 24 de 25 sujetos nuevos (predicho de antemano); sube con ketamina en 10 de 10 (pero no al controlar los mismos cambios espectrales); mayor antes de los sueños reportados en 25 de 39 (19 de 27 en el subconjunto estricto); no predice los reportes al controlar las mismas covariables (p = 0,28) |
| **K (perturbacional)** | Réplica | Pasa un banco sintético; estable con ketamina, como reportaron los autores de los datos con PCI; aún no probada aquí frente a la experiencia, y dos estudios publicados pequeños dan resultados opuestos |
| **X = K × F** | Sin probar | Requiere TMS-EEG registrado junto con reportes de experiencia |
| **U invertida** | Todavía no falsable | No se ha fijado de antemano dónde está el pico en ρ |
| **Modelo competidor I × F** | No descartado | Su resultado se invierte según el montaje de electrodos; en los datos de sueños, I fue *menor* antes de los reportes de experiencia (mayor en 12 de 39, p bilateral = 0,02, exploratorio) |
| **Pendiente espectral como ρ** | Descartada | Coloca el REM, la etapa de los sueños, en el extremo ordenado |

Las pruebas de robustez están en [`src/robustez_suenos.py`](src/robustez_suenos.py) y [`results/robustez_suenos.csv`](results/robustez_suenos.csv). No se prerregistraron.

### Cautelas

- **Factores de confusión conocidos explican el resultado de los sueños.** Con la potencia delta, el exponente 1/f y un índice muscular en el modelo (GEE logístico, 231 despertares, 39 sujetos), ni F (p = 0,65) ni ρ (p = 0,28) predicen los reportes. F y ρ están muy correlacionadas con esas medidas espectrales, así que esto no muestra que no tengan efecto, sino que estos datos no pueden separarlo. Código: [`src/covariables_suenos.py`](src/covariables_suenos.py); resultados: [`results/covariables_modelos.csv`](results/covariables_modelos.csv). Lo mismo ocurre con la ketamina ([`src/covariables_ketamina.py`](src/covariables_ketamina.py), [`results/covariables_ketamina_modelos.csv`](results/covariables_ketamina_modelos.csv)), donde los registros publicados están filtrados cerca de 45 Hz, así que solo hubo un índice aproximado de alta frecuencia (30–45 Hz). El plan se publicó en este repositorio antes de calcular las covariables, pero no en un registro independiente, así que el resultado es exploratorio.
- F y ρ están muy correlacionadas (0,76 dentro de cada sujeto en los datos de sueños), así que todavía no se pueden separar.
- Los efectos frente a la experiencia reportada son pequeños: F es un 3,6% mayor antes de los despertares con experiencia.
- Las predicciones se fecharon en un documento con historial antes de analizar, no en un registro formal, y el historial del repositorio no muestra su cronología. Todo análisis futuro se registrará en OSF antes de tocar los datos. Ver [`preregistro/`](preregistro/).

### Errores encontrados y corregidos

Documentados en detalle en [`docs/marco_es.md`](docs/marco_es.md):

1. Dos medidas espontáneas de K no llegaban a cero en el extremo ordenado.
2. Una normalización inestable hacía parecer más complejos a los canales independientes.
3. Se retiró una conclusión sobre I × F con 2 canales al probarla con 4.
4. Un recuento prerregistrado incluyó por un momento a dos sujetos que la regla excluía.
5. Los archivos de ketamina se ordenaron primero por fecha y no por número de registro, lo que mezcló las condiciones.

### Revisión externa

Un revisor independiente leyó el repositorio, volvió a correr la estadística de los sueños y planteó estos puntos. Cada uno se comprobó y se atiende aquí:

- **Nada de lo confirmado es propio del marco.** Aceptado: las etiquetas pasaron de "Apoyado" a "Consistente con la literatura previa".
- **Los resultados de los sueños son frágiles.** Confirmado al volver a correrlos (tabla de arriba).
- **ρ podría seguir lo mismo que F, y la U invertida todavía no puede fallar.** Aceptado: el próximo plan dice, según la evidencia publicada y con su incertidumbre, de qué lado del pico se espera que esté la vigilia.
- **La potencia de ondas lentas y la actividad muscular no están controladas.** Aceptado y probado: al controlarlas, ni F ni ρ predicen los reportes de sueños.
- **"Primera vez que se calcula la K perturbacional en humanos" era exagerado.** Corregido: es en esencia PCI sobre canales de superficie, así que el resultado de ketamina es una réplica.
- **El límite de Margolus-Levitin no restringe a un cerebro.** Aceptado: el techo energético de F se plantea ahora como una restricción biofísica (metabólica).
- **Las pruebas en Lean son correctas pero casi triviales.** Aceptado: comprueban la coherencia interna de la fórmula, no son evidencia a su favor.
- **El script de ketamina asigna las condiciones por orden de archivo.** Es la convención que documenta el propio readme de los datos; el script ahora lo cita.
- **Las referencias se citaron de memoria.** Las referencias científicas ya están comprobadas contra sus fuentes y figuran con revista, volumen y páginas en los documentos del marco; quedan dos por comprobar.

## Resultados principales

**Experiencia reportada en sueño N2** (DREAM, 39 sujetos, 287 despertares; la tabla junta todos los despertares, la figura promedia primero por persona):

| Tipo de despertar | F (bits/s) | ρ |
| --- | --- | --- |
| Sin experiencia (107) | 74,5 | 0,363 |
| Experiencia sin recuerdo (56) | 75,3 | 0,361 |
| Con experiencia (124) | 77,2 | 0,368 |

![](figuras/experiencia_es.png)

**Ketamina frente a vigilia** (TMS-EEG, 10 sujetos): K perturbacional 0,630 → 0,633 (sin cambio, lo que replica el resultado de PCI de los autores originales), F 109 → 114 bits/s, ρ 0,39 → 0,45 (los aumentos de F y ρ no sobreviven al control de los cambios espectrales).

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
formal/       pruebas en Lean 4 del núcleo matemático del modelo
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

1. **TMS-EEG con reportes de experiencia**, para probar K y la interacción K × F (unos 20 sujetos × 20 despertares). Ningún conjunto abierto lo tiene: en los datos DREAM los registros terminan antes del sonido del despertador ([`src/buscar_perturbacion.py`](src/buscar_perturbacion.py)). Dos estudios publicados lo hicieron, con muestras pequeñas y resultados opuestos; hemos preguntado a grupos de investigación por esos datos.
2. **Pasar a medidas perturbacionales.** F y ρ no aportan nada más allá del espectro de potencia, y su relación con la experiencia reportada no se replicó. Un banco sintético con sustitutos de igual espectro mostró que ninguna medida de diversidad espontánea probada (F, Lempel-Ziv espaciotemporal, número de estados distintos) capta diferenciación integrada, mientras que la K perturbacional sí ([`src/banco_mas_alla.py`](src/banco_mas_alla.py)). La siguiente prueba necesita respuestas a estimulación registradas junto con reportes de experiencia.
3. Datos de **psicodélicos en dosis alta** con reportes, para el extremo desordenado de la curva.
4. **Un preprint breve** con lo confirmado, lo que falló y lo que sigue abierto.

## Créditos

Los autores, la fuente y la licencia de cada conjunto de datos están en [`data/README.md`](data/README.md). Las referencias científicas están en [`docs/marco_es.md`](docs/marco_es.md).

## Licencia

Código: MIT. Cada conjunto de datos mantiene su propia licencia (ver [`data/README.md`](data/README.md)).
