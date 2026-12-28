from main import generar_turnos, resumen_carga

def test_sin_repeticion_seguida():
    t = generar_turnos(["Ana", "Bruno", "Carla"], dias=5)
    assert all(t[i][2] != t[i + 1][2] for i in range(len(t) - 1))

def test_carga_equilibrada():
    t = generar_turnos(["Ana", "Bruno", "Carla", "David"], dias=4)
    _, dif = resumen_carga(t)
    assert dif <= 1

def test_no_disponible_respetado():
    t = generar_turnos(["Ana", "Bruno", "Carla"], dias=3, no_disponibles={"Ana": {1, 2, 3}})
    assert all(p != "Ana" for _, _, p in t)

def test_error_sin_personal():
    try:
        generar_turnos([], dias=1); assert False
    except ValueError:
        pass

if __name__ == "__main__":
    test_sin_repeticion_seguida(); test_carga_equilibrada()
    test_no_disponible_respetado(); test_error_sin_personal()
    print("4 pruebas OK")
