class Libro:

    def __init__(self, titulo, autor, anio_publicacion, isbn, disponible=True):
        self.titulo = titulo
        self.autor = autor
        self.anio_publicacion = anio_publicacion
        self.isbn = isbn
        self.disponible = disponible
        self.__veces_prestado = 0  

    def __str__(self):
        return (f"Título: {self.titulo}, Autor: {self.autor}, "
                f"Año de Publicación: {self.anio_publicacion}, "
                f"Disponible: {self.disponible}, Prestado: {self.__veces_prestado} veces")

    def prestar(self):
        if self.disponible:
            self.disponible = False
            # 2. Incrementamos el contador solo cuando el préstamo es exitoso
            self.veces_prestado += 1  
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
        
    def get_veces_prestado(self):
        return self.__veces_prestado
    
    def set_veces_prestado(self, veces_prestado):
        self.__veces_prestado = veces_prestado

"--------------------------------------------------------------------------"        
mi_libro = Libro("Cien Años de Soledad", "Gabriel García Márquez", 1967,"asdasd",True)
mi_libro2 = Libro("1984", "George Orwell", 1949,"qweqwe",True)


print(mi_libro.prestar())
print(mi_libro2.prestar())

catalogo = [mi_libro, mi_libro2]




# Simulamos el proceso de prestar y devolver 6 veces
for i in range(6):
    mi_libro.prestar()
    mi_libro.devolver()

# Comprobamos si ahora es popular
print(mi_libro.popular())