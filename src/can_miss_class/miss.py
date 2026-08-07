from .disciplines import disciplines


class Miss:
    def __init__(self, discipline):
        self.discipline = discipline
        self.disciplines = disciplines

    @staticmethod
    def show_disciplines():
        print("Matérias disponíveis:")
        for discipline in disciplines:
            print(discipline)

    def check_can_miss(self, want_misses):
        discipline = disciplines.get(self.discipline.upper())
        if discipline is None:
            raise ValueError("Disciplina invalida")

        misses = discipline.get("misses", 0)
        twenty_five_presence = int(discipline["total_class"] * 0.25)
        new_quantity_misses = want_misses + misses
        if new_quantity_misses > twenty_five_presence:
            print("Você irá exceder o limite de faltas!")
            print(f"Faltas atuais: {misses}")
            print(f"Nova quantidade de faltas: {misses + want_misses}")
            print(f"Faltas permitidas: {twenty_five_presence}")

        if (
            new_quantity_misses < twenty_five_presence
            and twenty_five_presence - new_quantity_misses <= 4
        ):
            print("Você pode faltar, mas está próximo do limte de faltas!")
            print(f"Faltas atuais: {misses}")
            print(f"Nova quantidade de faltas: {misses + want_misses}")
            print(f"Faltas permitidas: {twenty_five_presence}")
        input("Pressione qualquer tecla...")
