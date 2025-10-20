from __future__ import annotations
from typing import List
from datetime import date



class Proyecto:
    def __init__(self, id:int, nombre:str, descripcion: str, fechaInicio: date, estado: str):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.fechaInicio = fechaInicio
        self.estado = estado