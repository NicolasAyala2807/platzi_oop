import json
from datetime import datetime

from biblioteca import Biblioteca
from libros import LibroFisico
from usuarios import Estudiante, Profesor


class Persistencia:
    def __init__(self, archivo="biblioteca.json") -> None:
        self.archivo = archivo

    def guardar_datos(self, biblioteca):
        datos = {
            "nombre": biblioteca.nombre,
            "usuarios": [usuario.__dict__ for usuario in biblioteca.usuarios],
            "libros": [libro.__dict__ for libro in biblioteca.libros],
            "fecha_guardado": datetime.now().isoformat(),
        }

        with open(self.archivo, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)

    def cargar_datos(self):
        with open(self.archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)

        biblioteca = Biblioteca(datos["nombre"])

        for datos_libro in datos["libros"]:
            libro = LibroFisico(
                titulo=datos_libro["titulo"],
                autor=datos_libro["autor"],
                isbn=datos_libro["isbn"],
                disponible=datos_libro["disponible"],
            )

            biblioteca.libros.append(libro)

        for datos_usuario in datos["usuarios"]:
            if "carrera" in datos_usuario["carrera"]:
                usuario = Estudiante(
                    nombre=datos_usuario["nombre"],
                    cedula=datos_usuario["cedula"],
                    carrera=datos_usuario["carrera"],
                )
            else:
                usuario = Profesor(
                    nombre=datos_usuario["nombre"], cedula=datos_usuario["cedula"]
                )

            biblioteca.usuarios.append(usuario)

        return biblioteca
