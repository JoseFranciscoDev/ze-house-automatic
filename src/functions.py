from .options import primary_options
from .utils import cut_option_key


def choose_a_option(choose: str):
    option = cut_option_key(
        choose,
    )
    if option is None:
        raise ValueError(
            "Opcao invalida!",
        )
    for i in primary_options:
        if i.startswith(option):
            primary_options.get(
                option,
                lambda: print(
                    "Escolha uma opcao valida",
                ),
            )["function"]()
