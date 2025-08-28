import json
import re
from datetime import datetime

# ----------------------------
# Clase Contacto
# ----------------------------
class Contacto:
    def __init__(self, id, nombre, telefono, fecha_nacimiento, correo, area):
        self.id = id
        self.nombre = nombre
        self.telefono = telefono
        self.fecha_nacimiento = fecha_nacimiento
        self.correo = correo
        self.area = area

    def __str__(self):
        return (f"ID: {self.id} | Nombre: {self.nombre} | Tel: {self.telefono} | "
                f"Fecha de Nacimiento: {self.fecha_nacimiento} | Correo: {self.correo} | Área: {self.area}")


# ----------------------------
# Clase Directorio
# ----------------------------
class Directorio:
    def __init__(self):
        self.contactos = []
        self.indice_telefonos = {}
        self.indice_ids = {}
        self.indice_areas = {}
        self.areas = ["Recursos Humanos", "Finanzas", "Sistemas", "Operaciones", "Gerencia"]

    # ---------- Validaciones ----------
    def validar_id(self, id):
        return id.isdigit() and len(id) <= 10 and id not in self.indice_ids

    def validar_nombre(self, nombre):
        return len(nombre.split()) >= 2

    def validar_telefono(self, telefono):
        return telefono.isdigit() and len(telefono) == 10 and telefono not in self.indice_telefonos

    def validar_correo(self, correo):
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(patron, correo)

    def validar_fecha_nacimiento(self, fecha):
        try:
            datetime.strptime(fecha, "%Y-%m-%d")
            return True
        except ValueError:
            return False

    # ---------- Funcionalidades ----------
    def agregar_contacto(self):
        # Validaciones paso a paso con FOR
        while True:
            id = input("Ingrese ID (máx 10 dígitos): ")
            if self.validar_id(id):
                break
            print("❌ ID inválido o repetido")

        while True:
            nombre = input("Ingrese Nombre completo (mínimo 2 palabras): ")
            if self.validar_nombre(nombre):
                break
            print("❌ Nombre inválido")

        while True:
            telefono = input("Ingrese Teléfono (10 dígitos): ")
            if self.validar_telefono(telefono):
                break
            print("❌ Teléfono inválido o ya existe")

        while True:
            fecha = input("Ingrese Fecha de nacimiento (YYYY-MM-DD): ")
            if self.validar_fecha_nacimiento(fecha):
                break
            print("❌ Fecha inválida")

        while True:
            correo = input("Ingrese Correo electrónico: ")
            if self.validar_correo(correo):
                break
            print("❌ Correo inválido")

        area = self.seleccionar_area()

        contacto = Contacto(id, nombre, telefono, fecha, correo, area)
        self.contactos.append(contacto)
        self.indice_ids[id] = contacto
        self.indice_telefonos[telefono] = contacto
        self.indice_areas.setdefault(area, []).append(contacto)
        print("✅ Contacto agregado con éxito")

    def seleccionar_area(self):
        print("\nÁreas disponibles:")
        for i, area in enumerate(self.areas, 1):
            print(f"{i}. {area}")
        while True:
            opcion = input("Seleccione área: ")
            if opcion.isdigit() and 1 <= int(opcion) <= len(self.areas):
                return self.areas[int(opcion) - 1]
            print("❌ Opción inválida")

    def mostrar_contactos(self):
        print("\n📒 Lista de contactos:")
        for c in sorted(self.contactos, key=lambda x: x.nombre):
            print(c)

    def buscar_por_telefono(self, tel):
        return self.indice_telefonos.get(tel, None)

    def buscar_por_id(self, id):
        return self.indice_ids.get(id, None)

    def buscar_por_area(self, area):
        return self.indice_areas.get(area, [])

    def eliminar_contacto_id(self, id):
        contacto = self.indice_ids.pop(id, None)
        if contacto:
            self.contactos.remove(contacto)
            self.indice_telefonos.pop(contacto.telefono, None)
            self.indice_areas[contacto.area].remove(contacto)
            print("✅ Contacto eliminado")
        else:
            print("❌ ID no encontrado")

    def guardar_datos(self, archivo="contactos.json"):
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump([c.__dict__ for c in self.contactos], f, indent=4)

    def cargar_datos(self, archivo="contactos.json"):
        try:
            with open(archivo, "r", encoding="utf-8") as f:
                datos = json.load(f)
                for d in datos:
                    c = Contacto(**d)
                    self.contactos.append(c)
                    self.indice_ids[c.id] = c
                    self.indice_telefonos[c.telefono] = c
                    self.indice_areas.setdefault(c.area, []).append(c)
            print("📂 Datos cargados")
        except FileNotFoundError:
            print("⚠️ No se encontró archivo, iniciando directorio vacío")


# ----------------------------
# Menú interactivo
# ----------------------------
def menu():
    directorio = Directorio()
    directorio.cargar_datos()

    opciones = {
        "1": directorio.agregar_contacto,
        "2": directorio.mostrar_contactos,
        "3": lambda: print(directorio.buscar_por_id(input("ID: "))),
        "4": lambda: print(directorio.buscar_por_telefono(input("Teléfono: "))),
        "5": lambda: print(directorio.buscar_por_area(input("Área: "))),
        "6": lambda: directorio.eliminar_contacto_id(input("ID: ")),
        "7": directorio.guardar_datos,
        "0": exit
    }

    while True:
        print("\n📌 MENÚ DIRECTORIO")
        print("1. Agregar contacto")
        print("2. Mostrar contactos")
        print("3. Buscar por ID")
        print("4. Buscar por Teléfono")
        print("5. Buscar por Área")
        print("6. Eliminar por ID")
        print("7. Guardar datos")
        print("0. Salir")
        opcion = input("Seleccione: ")
        accion = opciones.get(opcion, None)
        if accion:
            accion()
        else:
            print("❌ Opción inválida")


if __name__ == "__main__":
    menu()