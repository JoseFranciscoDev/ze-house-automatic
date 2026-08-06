from src.can_miss_class.can_miss import Miss


def start_can_miss():
    Miss.show_disciplines()
    discipline = input("Em qual disciplina você deseja faltar? ")
    want_misses = int(input("Quantas faltas você quer faltar hoje? "))
    miss = Miss(discipline)
    miss.check_can_miss(want_misses)
