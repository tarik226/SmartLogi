from enum import Enum as PyEnum


class Statut(PyEnum):
    CREE = 'cree'
    COLLECTE = 'collecte'
    ENSTOCK = 'enstock'
    ENTRANSIT = 'entransit'
    LIVRE = 'livre'


class Priorite(PyEnum):
    BASSE = 'basse'
    NORMALE = 'normale'
    HAUTE = 'haute'