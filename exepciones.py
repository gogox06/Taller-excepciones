#Javier Santiago Paez Penagos
#Diego Alberto Durango Corredor 
#Universidad de La Salle 


#1. 
import re

def validar_correo(correo: str) -> bool:
    patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(patron, correo) is not None

# Ejemplo
correo = "usuario@dominio.com"
print("Correo válido" if validar_correo(correo) else "Correo inválido")




#2.

def crear_inventario():
    return [
        {"talla": 40, "color": "negro", "tipo": "deportivo"},
        {"talla": 38, "color": "blanco", "tipo": "formal"},
        {"talla": 42, "color": "rojo", "tipo": "casual"},
    ]

def validar_disponibilidad(inventario, talla, color, tipo):
    for zapato in inventario:
        if zapato["talla"] == talla and zapato["color"] == color and zapato["tipo"] == tipo:
            return True
    return False

# Ejemplo
inventario = crear_inventario()
print("Disponible" if validar_disponibilidad(inventario, 40, "negro", "deportivo") else "No disponible")


#3. 

from datetime import datetime

def calcular_edad(fecha_nacimiento: str) -> int:
    nacimiento = datetime.strptime(fecha_nacimiento, "%d/%m/%Y")
    hoy = datetime.today()
    edad = hoy.year - nacimiento.year
    if (hoy.month, hoy.day) < (nacimiento.month, nacimiento.day):
        edad -= 1
    return edad

# Ejemplo
print("Edad:", calcular_edad("14/04/2000"))

fecha_nacimiento = datetime.strptime(input("Ingrese su fecha de nacimiento (YYYY-MM-DD): "), "%Y-%m-%d")
print("Su edad es:", calcular_edad(fecha_nacimiento))


#4. 

def calcular_nomina(sueldo_mensual: float, auxilio_transporte: float = 162000) -> dict:
    pago_quincena = sueldo_mensual / 2
    total = pago_quincena + (auxilio_transporte / 2)
    return {
        "sueldo_mensual": sueldo_mensual,
        "pago_quincena": pago_quincena,
        "auxilio_transporte": auxilio_transporte / 2,
        "total_pagar": total
    }

# Ejemplo
resultado = calcular_nomina(2000000)
print(resultado)


#5. 

def guardar_palabras(archivo: str, palabras: list):
    with open(archivo, "w", encoding="utf-8") as f:
        for palabra in palabras:
            f.write(palabra + "\n")

def main():
    palabras = ["código", "profesional", "zapato", "correo", "nómina",
                "función", "lista", "diccionario", "archivo", "Python"]
    guardar_palabras("palabras.txt", palabras)
    print("Archivo creado con éxito.")

main()