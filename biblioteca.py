from exceptions import LibroNoDisponibleError, UsuarioNoEncontradoError


class Biblioteca:
    def __init__(self, nombre) -> None:
        self.nombre = nombre
        self.libros = []
        self.usuarios = []

    def libros_disponibles(self):
        libros = [libro for libro in self.libros if libro.disponible]

        return set(libros)

    def buscar_usuario(self, cedula):
        for usuario in self.usuarios:
            if usuario.cedula == cedula:
                print(f"{usuario.cedula}: {usuario.nombre_completo}")
                return usuario

        raise UsuarioNoEncontradoError(
            f"El usuario con la cedula: {cedula} no fue encontrado en el sistema"
        )

    def buscar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo == titulo and libro.disponible:
                return libro

        raise LibroNoDisponibleError(f"El libro: {titulo} no fue encontrado.")
