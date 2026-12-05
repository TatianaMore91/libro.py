class Libro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.pagina_actual = 0
        self.leido = False

    def leer(self, cantidad_paginas):
        if cantidad_paginas <= 0:
            print("Ingresa una cantidad de páginas mayor que cero.")
            return

        self.pagina_actual += cantidad_paginas

        if self.pagina_actual >= self.paginas:
            self.pagina_actual = self.paginas
            self.leido = True
            print(f"¡Terminaste de leer '{self.titulo}'!")
        else:
            print(f"Vas por la página {self.pagina_actual} de {self.paginas} en '{self.titulo}'.")

    def mostrar_info(self):
        estado = "Leído" if self.leido else "En progreso"
        print(f"Título: {self.titulo} | Autor: {self.autor} | Páginas: {self.paginas} | Estado: {estado}")

libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
libro2 = Libro("Clean Code", "Robert C. Martin", 464)

libro1.mostrar_info()
libro1.leer(120)
libro1.leer(400)
libro1.mostrar_info()

print("-" * 40)

libro2.mostrar_info()
libro2.leer(50)
libro2.mostrar_info()
    
