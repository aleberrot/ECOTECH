from __future__ import annotations
from typing import List
from datetime import date



class Proyecto:
    def __init__(self, id_proyecto:int, nombre:str, descripcion: str, fecha_inicio: date, estado: str):
        self.id_proyecto = id_proyecto
        self.nombre = nombre
        self.descripcion = descripcion
        self.fecha_inicio = fecha_inicio
        self.estado = estado