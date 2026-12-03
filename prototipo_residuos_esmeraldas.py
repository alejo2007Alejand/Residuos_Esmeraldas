"""
Prototipo: Sistema de reportes de residuos y recoleccion municipal
Problema real: facilitar el registro y seguimiento de puntos con basura
acumulada en la ciudad de Esmeraldas.
"""

class Ciudadano:
    def __init__(self, nombre, sector, telefono):
        self.nombre = nombre
        self.sector = sector
        self.telefono = telefono
        self.reportes = []

    def registrar_reporte(self, reporte):
        self.reportes.append(reporte)
        print(f"{self.nombre} registro el reporte {reporte.codigo}.")

    def consultar_reportes(self):
        if not self.reportes:
            print(f"{self.nombre} aun no tiene reportes.")
            return
        for reporte in self.reportes:
            print(reporte.mostrar_informacion())


class ReporteResiduo:
    def __init__(self, codigo, ubicacion, tipo_residuo, descripcion):
        if not ubicacion or not ubicacion.strip():
            raise ValueError("La ubicacion del reporte no puede estar vacia.")

        self.codigo = codigo
        self.ubicacion = ubicacion.strip()
        self.tipo_residuo = tipo_residuo
        self.descripcion = descripcion
        self.estado = "Pendiente"

    def actualizar_estado(self, nuevo_estado):
        estados_validos = ["Pendiente", "En proceso", "Atendido"]
        if nuevo_estado in estados_validos:
            self.estado = nuevo_estado
            print(f"Reporte {self.codigo}: estado actualizado.")
        else:
            print("Estado no valido.")

    def mostrar_informacion(self):
        return (
            f"Codigo: {self.codigo} | Ubicacion: {self.ubicacion} | "
            f"Residuo: {self.tipo_residuo} | Estado: {self.estado}"
        )


class ServicioRecoleccion:
    def __init__(self, nombre, zona, horario):
        self.nombre = nombre
        self.zona = zona
        self.horario = horario
        self.reportes_asignados = []

    def asignar_reporte(self, reporte):
        if reporte not in self.reportes_asignados:
            self.reportes_asignados.append(reporte)
            reporte.actualizar_estado("En proceso")
            print(f"Reporte {reporte.codigo} asignado a {self.nombre}.")
        else:
            print("Este reporte ya fue asignado.")

    def atender_reporte(self, reporte):
        if reporte in self.reportes_asignados:
            reporte.actualizar_estado("Atendido")
            print(f"Atencion registrada en {reporte.ubicacion}.")
        else:
            print("Primero debe asignar el reporte al servicio.")


# ---------------- OBJETOS Y PRUEBAS ----------------

# Se crean dos ciudadanos.
ciudadano1 = Ciudadano("Ana Torres", "Las Palmas", "0990000001")
ciudadano2 = Ciudadano("Luis Vera", "Centro de Esmeraldas", "0990000002")

# Se crean dos reportes de puntos con residuos acumulados.
reporte1 = ReporteResiduo(
    "R-001", "Las Palmas", "Organicos",
    "Acumulacion de residuos junto al parque."
)
reporte2 = ReporteResiduo(
    "R-002", "Sector centro", "Plasticos",
    "Fundas y botellas cerca de una parada."
)

# Los ciudadanos registran sus reportes.
ciudadano1.registrar_reporte(reporte1)
ciudadano2.registrar_reporte(reporte2)

# Se crea un servicio y se asignan los reportes.
servicio = ServicioRecoleccion(
    "Cuadrilla Municipal 1", "Zona urbana", "08:00 a 16:00"
)
servicio.asignar_reporte(reporte1)
servicio.asignar_reporte(reporte2)

# Se consulta la informacion y se registra la atencion.
ciudadano1.consultar_reportes()
servicio.atender_reporte(reporte1)
ciudadano2.consultar_reportes()


# Prueba adicional de validacion de ubicacion.
try:
    ReporteResiduo("R-003", "   ", "Plasticos",
                  "Prueba de ubicacion vacia.")
except ValueError as error:
    print(f"Validacion correcta: {error}")
