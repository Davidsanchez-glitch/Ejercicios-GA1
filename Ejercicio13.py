# Ejercicio13 JDSO

# Constante (por converción, se escriben en mayúsculas)
# JDSO
SALARIO_BASE = 3500.00             # Salario mensual en quetzales
BONO_PRODUCTIVIDAD = 500.00        # Bono mensual fijo
IMPUESTO = 0.12                    # 12% de impuesto sobre el salario total

# Datos del empleado (variables)
# JDSO
nombre_empleado = "David Sanchez"
es_empleado_fijo = True

# Calculo de salario bruto (salario base + bono)
# JDSO
salario_bruto = SALARIO_BASE + BONO_PRODUCTIVIDAD

# Calculo del descuento por impuestos
# JDSO
descuento = salario_bruto * IMPUESTO

# Calculo del salario neto
# JDSO
salario_neto = salario_bruto - descuento

# Mostrar información
# JDSO
print("Nombre del empleado:", nombre_empleado)
print("¿Empleado fijo ?: ", es_empleado_fijo)
print("Salario base:", SALARIO_BASE)
print("Bono de productividad:", BONO_PRODUCTIVIDAD)
print("Salario bruto:", salario_bruto)
print("Descuento nor imnuesto:", descuento)
print("Salario neto:", salario_neto)
