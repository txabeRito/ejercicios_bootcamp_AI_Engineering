"""
Autor: Daniel Ruiz Chaverri
Fecha: diciembre 2026
Descripción: intento de programar el juego de la Fallera Calavera
"""

import cartas
import mazo


mazo = mazo.Mazo()

mazo.agregar(cartas.la_alcaldesa_perpetua)
print(len(mazo.cartas))
