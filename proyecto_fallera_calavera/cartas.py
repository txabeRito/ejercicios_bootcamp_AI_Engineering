class Carta:

    def __init__(self, nombre, tipo):
        self.nombre = nombre
        self.tipo = tipo

    def __str__(self):
        return self.nombre + ", de tipo '" + self.tipo + "'."


class CartaAzul(Carta):

    def __init__(self, nombre, ataque, defensa):
        super().__init__(nombre, "Guerrero")
        self.ataque = ataque
        self.defensa = defensa

class CartaAmarilla(Carta):

    def __init__(self, nombre, subtipo):
        super().__init__(nombre, "Tesoro")
        self.subtipo = subtipo

class CartaMorada(Carta):

    def __init__(self, nombre, efecto):
        super().__init__(nombre, "Mágica")
        self.efecto = efecto 
       
la_alcaldesa_perpetua = CartaAzul("La Alcaldesa Perpetua", 4, 2)
el_conill = CartaAmarilla("El Conill", "Ingredient")
la_muralla_de_morella = CartaMorada("La Muralla de Morella", "defensaAumentada")

if __name__ == "__main__":
    print(la_alcaldesa_perpetua.ataque)
    print(el_conill.subtipo)
    print(la_muralla_de_morella.efecto)