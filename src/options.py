from src.can_miss_class.start import start_can_miss

primary_options = {
    "1": {
        "label": "1 - Conferir os últimos 10 emails",
        "function": lambda: print("Ainda não implementado"),
    },
    "2": {
        "label": "2 - Conferir se posso faltar hoje",
        "function": start_can_miss,
    },
}
