from abc import ABC, abstractmethod
from typing import Protocol

from exceptions import TituloInvalidoError


class SolicitanteProtocol(Protocol):
    def solcitar_libro(self, titulo: str) -> str:
        """Método que debe implementar cualquier solicitante"""


class UserBase(ABC):
    @abstractmethod
    def solicitar_libro(self):
        pass


class User:
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula

    def solicitar_libro(self, titulo):
        return f"Solicitud de libro '{titulo}' realizada"

    @property
    def nombre_completo(self):
        return f"{self.nombre}"


class Estudiante(User):
    def __init__(self, nombre, cedula, carrera):
        super().__init__(nombre, cedula)
        self.carrera = carrera
        self.limite_libros = 3
        self.libros_prestados = []

    def solicitar_libro(self, titulo):

        if not titulo:
            raise TituloInvalidoError(f"El libro con el título: {titulo}, no es valido")
        if len(self.libros_prestados) < self.limite_libros:
            self.libros_prestados.append(titulo)
            return f"Prestamo: {titulo} autorizado"
        else:
            return f"No puedes solicitar más libros, limite alcanzado: {self.limite_libros}"

    def devolver_libro(self, titulo):
        self.libros_prestados.remove(titulo)
        return f"{titulo} devuelto"


class Profesor(User):
    def __init__(self, nombre, cedula):
        super().__init__(nombre, cedula)
        self.limite_libros = None
        self.libros_prestados = []

    def solicitar_libro(self, titulo):
        self.libros_prestados.append(titulo)
        return f"Prestamo: {titulo} autorizado"

    def devolver_libro(self, titulo):
        self.libros_prestados.remove(titulo)
        return f"{titulo} devuelto"
