"""Programador de guardias: turnos equilibrados sin repeticiones seguidas.

Reparte los turnos de guardia de un ejercicio entre el personal disponible
buscando dos cosas: que nadie repita turno justo después del anterior y que
la carga total quede lo más pareja posible entre todos.
"""
from collections import Counter


def generar_turnos(personas, dias, turnos_por_dia=3, no_disponibles=None):
    """Devuelve lista de (dia, turno, persona). no_disponibles: dict persona->set(dias)."""
    if not personas:
        raise ValueError("Se necesita al menos una persona")
    if dias <= 0 or turnos_por_dia <= 0:
        raise ValueError("dias y turnos_por_dia deben ser positivos")
    no_disponibles = no_disponibles or {}
    carga = Counter({p: 0 for p in personas})
    turnos, anterior = [], None
    for dia in range(1, dias + 1):
        for turno in range(1, turnos_por_dia + 1):
            candidatos = [p for p in personas if dia not in no_disponibles.get(p, set())]
            if not candidatos:
                raise ValueError(f"Sin personal disponible el día {dia}")
            # Menor carga primero; evitar repetir a la persona del turno anterior si hay alternativa.
            candidatos.sort(key=lambda p: (carga[p], personas.index(p)))
            elegido = next((p for p in candidatos if p != anterior), candidatos[0])
            turnos.append((dia, turno, elegido))
            carga[elegido] += 1
            anterior = elegido
    return turnos


def resumen_carga(turnos):
    carga = Counter(p for _, _, p in turnos)
    return dict(carga), (max(carga.values()) - min(carga.values()) if carga else 0)


if __name__ == "__main__":
    personal = ["Ana", "Bruno", "Carla", "David", "Elena"]
    turnos = generar_turnos(personal, dias=4, no_disponibles={"Elena": {2}})
    for dia, turno, persona in turnos:
        print(f"Día {dia} turno {turno}: {persona}")
    carga, diferencia = resumen_carga(turnos)
    print("Carga por persona:", carga)
    print("Diferencia máxima de carga:", diferencia)
