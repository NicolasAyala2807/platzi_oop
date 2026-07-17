from biblioteca import Biblioteca
from data import data_estudiantes, data_libros
from exceptions import LibroNoDisponibleError, UsuarioNoEncontradoError
from users import Profesor

biblioteca = Biblioteca("platzi")
Profesor = Profesor("Juan", "12341")

biblioteca.usuarios = data_estudiantes
biblioteca.libros = data_libros


print("Bienvenido a la biblioteca Platzi")
print("Libros disponibles")
for titulo in biblioteca.libros_disponibles():
    print(f" - {titulo}")
print()


cedula = input("Digite el número de cédula: ")
try:
    usuario = biblioteca.buscar_usuario(cedula)
    print(usuario.cedula, usuario.nombre)
except UsuarioNoEncontradoError as e:
    print(e)


titulo = input("Ingresa el título:")
try:
    libro = biblioteca.buscar_libro(titulo)
    print(f"{titulo} encontrado con exito.")
except LibroNoDisponibleError as e:
    print(e)


resultado = usuario.solicitar_libro(libro.titulo)
print(f"\n {resultado}")

try:
    resultado_prestar = libro.prestar()
    print(f"\n {resultado_prestar}")
except LibroNoDisponibleError as e:
    print(e)
