from typing import Protocol

from exceptions import LibroNoDisponibleError


class LibroProtocol(Protocol):
    def prestar(self) -> str:
        """Metodo de prestar un libro"""

    def devolver(self) -> str:
        """Metodo de devolver un libro"""

    def calcular_duracion(self) -> str:
        """Metodo de calcular la duración"""


class Libro:
    def __init__(self, titulo, autor, isbn, disponible=True):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = disponible
        self.__veces_prestado = 0

    def __str__(self):
        return (
            f"Título: {self.titulo}, Autor: {self.autor}, "
            f"Año de Publicación: {self.anio_publicacion}, "
            f"Disponible: {self.disponible}, Prestado: {self.__veces_prestado} veces"
        )

    def prestar(self):
        if not self.disponible:
            raise LibroNoDisponibleError(f" '{self.titulo}' no está disponible")

        if self.disponible:
            self.disponible = False
            self.__veces_prestado += 1
            return f"El libro '{self.titulo}' ha sido prestado exitosamente."
        else:
            return f"Lo siento, '{self.titulo}' ya está prestado actualmente."

    def devolver(self):
        if not self.disponible:
            self.disponible = True
            return f"El libro '{self.titulo}' ha sido devuelto exitosamente."
        else:
            return f"El libro '{self.titulo}' ya estaba en la biblioteca."

    def popular(self):
        if self.__veces_prestado > 5:
            return f"¡{self.titulo} es un libro popular! (Prestado {self.__veces_prestado} veces)"
        else:
            return f"'{self.titulo}' aún no califica como popular. (Prestado {self.__veces_prestado} veces)"

    def agregar(self):
        return f"¡Libro agregado exitosamente! \n - Título: {self.titulo} \n - Autor: {self.autor} \n - Año de publicación: {self.anio_publicacion} \n - Isbn: {self.isbn}"

    def get_veces_prestado(self):
        return self.__veces_prestado

    def set_veces_prestado(self, veces_prestado):
        self.__veces_prestado = veces_prestado


class LibroFisico(Libro):
    def calcular_duracion(self):
        return "7 días"


class LibroFigital(Libro):
    def calcular_duracion(self):
        return "14 días"
