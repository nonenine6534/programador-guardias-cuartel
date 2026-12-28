# Programador de guardias

## Problema que resuelve
Repartir turnos de guardia a mano en un ejercicio suele acabar en dos fallos: la misma persona repite turno seguido (cansancio) y unos cargan muchos más turnos que otros (injusto). Este programa genera el cuadrante automáticamente evitando ambas cosas y respetando los días en que alguien no está disponible.

## Qué hace
- `generar_turnos(personas, dias, turnos_por_dia, no_disponibles)`: asigna cada turno a la persona con menor carga acumulada, evitando repetir a la del turno anterior si hay alternativa.
- `resumen_carga(turnos)`: carga por persona y diferencia máxima (con el algoritmo queda en 0 o 1).
- Valida entradas: sin personal o sin nadie disponible un día, lanza `ValueError` en vez de generar un cuadrante falso.

## Cómo ejecutarlo
```bash
python3 main.py        # demo: 5 personas, 4 días, Elena no disponible el día 2
python3 test_main.py   # 4 pruebas
```
Sin dependencias externas (solo biblioteca estándar de Python 3).

## Ejemplo de salida
```
Día 1 turno 1: Ana
Día 1 turno 2: Bruno
...
Carga por persona: {'Ana': 3, 'Bruno': 3, 'Carla': 2, 'David': 2, 'Elena': 2}
Diferencia máxima de carga: 1
```

## Nota

Proyecto educativo de simulación/gestión de Carlos Destrades (nonenine6534), parte de su serie de repositorios de práctica. Sin instrucciones de armas ni datos reales sensibles; los datos de ejemplo son inventados.
