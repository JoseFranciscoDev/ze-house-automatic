from src.can_miss_class.miss import Miss
from src.utils import clear_console


def start_can_miss():
    clear_console()
    Miss.show_disciplines()
    discipline = input("Em qual disciplina você deseja faltar? ")
    want_misses = int(input("Quantas faltas você quer faltar hoje? "))
    miss = Miss(discipline)
    miss.check_can_miss(want_misses)
