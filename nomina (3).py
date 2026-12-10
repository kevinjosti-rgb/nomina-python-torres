"""
Sistema de nómina en Python - Programación I (Unidad 2)
Calcula el rol de pagos mensual de un empleado en Ecuador.
"""

import math  # se usa solo para rechazar valores como "inf" o "nan"

# ---------------------------------------------------------------------------
# CONSTANTES DEL PROGRAMA
# ---------------------------------------------------------------------------
HORAS_MENSUALES = 240        # base para calcular el valor de la hora
RECARGO_HORAS_EXTRA = 1.5    # recargo del 50 %
PORCENTAJE_IESS = 0.0945     # aporte personal al IESS (9,45 %)
MAX_HORAS_EXTRA = 60         # límite de horas extra al mes
ANCHO_RECIBO = 50            # ancho del recibo en caracteres


# ---------------------------------------------------------------------------
# FUNCIONES PARA PEDIR DATOS (nunca dejan que el programa se cierre)
# ---------------------------------------------------------------------------
def pedir_texto(mensaje):
    """Pide un texto y repite la pregunta mientras esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("  Error: este dato no puede estar vacío.")


def pedir_decimal(mensaje, minimo, incluye_minimo, maximo=None):
    """
    Pide un número decimal (float) y lo valida con try/except.
    - minimo: valor mínimo permitido.
    - incluye_minimo: True si el mínimo es válido (>=), False si no (>).
    - maximo: si se indica, el valor no puede superarlo.
    """
    while True:
        try:
            # Se acepta la coma como separador decimal (ej. 450,50)
            valor = float(input(mensaje).strip().replace(",", "."))
            if not math.isfinite(valor):
                raise ValueError
        except ValueError:
            print("  Error: ingrese un número válido (use solo dígitos y punto decimal).")
            continue

        # Validación del rango permitido
        if incluye_minimo and valor < minimo:
            print(f"  Error: el valor debe ser mayor o igual a {minimo:.2f}.")
        elif not incluye_minimo and valor <= minimo:
            print(f"  Error: el valor debe ser mayor que {minimo:.2f}.")
        elif maximo is not None and valor > maximo:
            print(f"  Error: el valor no puede ser mayor a $ {maximo:.2f}.")
        else:
            return valor


def pedir_entero(mensaje, minimo, maximo):
    """Pide un número entero (int) entre minimo y maximo (inclusive)."""
    while True:
        try:
            valor = int(input(mensaje).strip())
        except ValueError:
            print("  Error: ingrese un número entero válido (sin letras ni decimales).")
            continue

        if valor < minimo or valor > maximo:
            print(f"  Error: el valor debe estar entre {minimo} y {maximo}.")
        else:
            return valor


# ---------------------------------------------------------------------------
# VALIDACIÓN DE LA CÉDULA ECUATORIANA (MÓDULO 10)
# ---------------------------------------------------------------------------
def validar_cedula(cedula):
    """
    Revisa una cédula ecuatoriana.
    Devuelve una tupla (es_valida, mensaje).
    """
    # a) Exactamente 10 caracteres y todos numéricos
    if len(cedula) != 10 or not cedula.isdigit():
        return False, "La cédula debe tener exactamente 10 dígitos numéricos."

    # b) Código de provincia: 01 a 24, o 30 (ecuatorianos en el exterior)
    provincia = int(cedula[0:2])
    if not ((1 <= provincia <= 24) or provincia == 30):
        return False, "Los dos primeros dígitos (provincia) deben estar entre 01 y 24, o ser 30."

    # c) El tercer dígito debe ser menor que 6
    if int(cedula[2]) >= 6:
        return False, "El tercer dígito de la cédula debe ser menor que 6."

    # d) y e) Multiplicar los 9 primeros dígitos por los coeficientes y sumar
    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    suma = 0
    for posicion in range(9):
        producto = int(cedula[posicion]) * coeficientes[posicion]
        if producto > 9:
            producto = producto - 9   # si el resultado es mayor que 9, se resta 9
        suma = suma + producto

    # f) Dígito verificador esperado
    residuo = suma % 10
    if residuo == 0:
        digito_verificador = 0
    else:
        digito_verificador = 10 - residuo

    # g) Comparar con el décimo dígito
    if digito_verificador != int(cedula[9]):
        return False, "El dígito verificador no coincide: la cédula no es válida."

    return True, "Cédula válida."


# ---------------------------------------------------------------------------
# FUNCIONES PARA EL RECIBO
# ---------------------------------------------------------------------------
def linea_valor(etiqueta, valor):
    """Devuelve una línea alineada: etiqueta a la izquierda, valor a la derecha."""
    dinero = f"$ {valor:.2f}"
    return f"  {etiqueta:<{ANCHO_RECIBO - 4 - len(dinero)}}{dinero}"


def linea_texto(etiqueta, texto):
    """Devuelve una línea alineada para datos que no son dinero."""
    return f"  {etiqueta:<15}{texto}"


# ---------------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------------------
def main():
    print("=" * ANCHO_RECIBO)
    print("SISTEMA DE NÓMINA - ROL DE PAGOS MENSUAL".center(ANCHO_RECIBO))
    print("=" * ANCHO_RECIBO)

    # --- Ingreso de datos personales -------------------------------------
    nombre = pedir_texto("Nombre del empleado: ")

    # La cédula se valida de inmediato; si es inválida no se calcula nada
    cedula = input("Número de cédula: ").strip()
    cedula_valida, mensaje_cedula = validar_cedula(cedula)
    if not cedula_valida:
        print(f"\n  CÉDULA INVÁLIDA: {mensaje_cedula}")
        print("  No se realizará el cálculo de la nómina.")
        return
    print("  Cédula válida.")

    cargo = pedir_texto("Cargo: ")

    # --- Ingreso de datos económicos -------------------------------------
    sueldo_base = pedir_decimal("Sueldo base mensual (USD): ", 0, False)
    horas_extra = pedir_entero(
        f"Horas extra trabajadas en el mes (0 a {MAX_HORAS_EXTRA}): ", 0, MAX_HORAS_EXTRA
    )
    bono = pedir_decimal("Bono adicional (USD, puede ser 0): ", 0, True)
    comisiones = pedir_decimal("Comisiones por ventas (USD, puede ser 0): ", 0, True)

    # --- Cálculo de ingresos ---------------------------------------------
    valor_hora = sueldo_base / HORAS_MENSUALES
    pago_horas_extra = horas_extra * valor_hora * RECARGO_HORAS_EXTRA
    total_ingresos = sueldo_base + pago_horas_extra + bono + comisiones

    # --- Anticipos: no pueden superar el total de ingresos ---------------
    # Se pide después de calcular los ingresos para poder compararlos
    print(f"  (Total de ingresos calculado: $ {total_ingresos:.2f})")
    anticipos = pedir_decimal(
        "Anticipos o préstamos a descontar (USD): ", 0, True, maximo=total_ingresos
    )

    # --- Cálculo de descuentos y sueldo neto -----------------------------
    aporte_iess = total_ingresos * PORCENTAJE_IESS
    total_descuentos = aporte_iess + anticipos
    sueldo_neto = total_ingresos - total_descuentos

    # --- Clasificación según el sueldo neto ------------------------------
    if sueldo_neto < 500:
        rango = "Rango bajo"
    elif sueldo_neto <= 1000:
        rango = "Rango medio"
    else:
        rango = "Rango alto"

    # --- Recibo final ----------------------------------------------------
    print()
    print("=" * ANCHO_RECIBO)
    print("ROL DE PAGOS MENSUAL".center(ANCHO_RECIBO))
    print("=" * ANCHO_RECIBO)
    print(linea_texto("Empleado:", nombre))
    print(linea_texto("Cédula:", cedula))
    print(linea_texto("Cargo:", cargo))
    print("-" * ANCHO_RECIBO)
    print("  INGRESOS")
    print(linea_valor("Sueldo base", sueldo_base))
    print(linea_valor(f"Horas extra ({horas_extra} h al 150%)", pago_horas_extra))
    print(linea_valor("Bono adicional", bono))
    print(linea_valor("Comisiones por ventas", comisiones))
    print(linea_valor("TOTAL INGRESOS", total_ingresos))
    print("-" * ANCHO_RECIBO)
    print("  DESCUENTOS")
    print(linea_valor("Aporte personal IESS (9,45%)", aporte_iess))
    print(linea_valor("Anticipos / préstamos", anticipos))
    print(linea_valor("TOTAL DESCUENTOS", total_descuentos))
    print("=" * ANCHO_RECIBO)
    print(linea_valor("SUELDO NETO A RECIBIR", sueldo_neto))
    print(linea_texto("Clasificación:", rango))
    print("=" * ANCHO_RECIBO)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
    # Evita que la ventana del ejecutable se cierre sola al terminar
    input("\nPresione Enter para salir...")
