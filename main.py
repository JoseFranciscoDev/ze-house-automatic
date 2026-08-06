from src.functions import choose_a_option
from src.options import primary_options
from src.utils import clear_console

while True:
    clear_console()
    print("Bem-Vindo a Ze house.")
    print("O que você quer fazer hoje?")
    for i in primary_options.values():
        print(i["label"])
    choose = input()
    choose_a_option(choose)
