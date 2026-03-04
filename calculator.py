def calcular_tarifa(
    gastos_mensuales,
    horas_trabajadas_mes,
    margen_ganancia,
    impuestos=0,
    ahorro=0
):
    if horas_trabajadas_mes <= 0:
        raise ValueError("Las horas trabajadas deben ser mayores a 0")

    costo_base = gastos_mensuales / horas_trabajadas_mes

    tarifa = costo_base * (1 + margen_ganancia / 100)

    
    tarifa *= (1 + impuestos / 100)

    
    tarifa *= (1 + ahorro / 100)

    return tarifa


def calcular_proyecto(tarifa_hora, horas_proyecto):
    return tarifa_hora * horas_proyecto