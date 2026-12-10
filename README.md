# Sistema de nómina en Python

- **Autor:** Kevin Jostin Torres Magallanes ([@kevinjosti-rgb](https://github.com/kevinjosti-rgb))
- **Asignatura:** Programación I — Unidad 2
- **Carrera:** Ingeniería en Redes Inteligentes y Ciberseguridad
- **Universidad:** Universidad Ecotec

## Descripción

Programa de consola en Python que calcula el rol de pagos mensual de un empleado en Ecuador. Solicita los datos del trabajador, verifica que su número de cédula sea válido (algoritmo del dígito verificador, módulo 10), calcula ingresos y descuentos, y muestra un recibo ordenado con el sueldo neto a recibir y la clasificación del empleado por rango salarial.

### Qué hace

- Solicita nombre, cédula, cargo, sueldo base, horas extra, bono y anticipos.
- Valida la cédula ecuatoriana (longitud, provincia, tercer dígito y dígito verificador) antes de calcular. Si es inválida, el programa se detiene con un mensaje claro.
- Controla los errores de ingreso con `try/except ValueError` y bucles `while`: el programa no se cierra si se escriben letras donde se espera un número.
- Valida rangos: sueldo base mayor que 0, horas extra entre 0 y 60, anticipos no mayores al total de ingresos.
- Calcula valor de la hora, pago de horas extra (recargo del 50 %), total de ingresos, aporte personal al IESS (9,45 %), total de descuentos y sueldo neto.
- Clasifica al empleado: menos de $500 → Rango bajo; de $500 a $1000 → Rango medio; más de $1000 → Rango alto.

## Cómo ejecutar el programa

Requiere tener [Python 3](https://www.python.org/downloads/) instalado.

**macOS y Linux:**

```bash
python3 nomina.py
```

**Windows:**

```bash
py nomina.py
```

## Captura del recibo generado

![Recibo generado por el programa](recibo.png)

## Fórmulas utilizadas

| Concepto | Fórmula |
|---|---|
| Valor de la hora | sueldo base / 240 |
| Pago de horas extra | horas extra × valor de la hora × 1,5 |
| Total de ingresos | sueldo base + pago de horas extra + bono |
| Aporte personal al IESS | total de ingresos × 9,45 % |
| Total de descuentos | aporte al IESS + anticipos |
| Sueldo neto | total de ingresos − total de descuentos |

## Ejecutable

El programa puede convertirse en un ejecutable con PyInstaller para usarlo sin tener Python instalado:

```bash
# macOS / Linux
pip3 install pyinstaller
pyinstaller --onefile nomina.py

# Windows
py -m pip install pyinstaller
py -m PyInstaller --onefile nomina.py
```

El ejecutable se genera en la carpeta `dist`. Las carpetas `build` y `dist` no se suben al repositorio (están excluidas en `.gitignore`).

## Mejoras de los colaboradores

| Colaborador | Usuario de GitHub | Mejora realizada | Commit |
|---|---|---|---|
| [Nombre del compañero 1] | [usuario1] | [Descripción de la mejora] | [Enlace](URL_DEL_COMMIT_1) |
| [Nombre del compañero 2] | [usuario2] | [Descripción de la mejora] | [Enlace](URL_DEL_COMMIT_2) |
| [Nombre del compañero 3] | [usuario3] | [Descripción de la mejora] | [Enlace](URL_DEL_COMMIT_3) |

## Estructura del repositorio

```
nomina-python-torres/
├── nomina.py      # Código fuente del programa
├── recibo.png     # Captura del recibo generado
├── README.md      # Este archivo
└── .gitignore     # Excluye build/ y dist/
```
