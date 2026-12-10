import random
import config

VALID_NUMBERS = ['2', '4', '6', '8', '10', '12', '20', '100']
DICE_NUMBERS = ["d2", "d4", "d6", "d8", "d10", "d12", "d20", "d100"]
DICE_CONVERSION = {"d2": 2, "d4": 4, "d6": 6, "d8": 8, "d10": 10, "d12": 12, "d20": 20, "d100": 100}

def throw(message):
    if message is None:
        return config.RESPONSES['generic_error']
    elif hasattr(message, "text") and isinstance(message.text, str):
        args = message.text.split()
                
        if len(args) != 2:
            return config.RESPONSES['dice_error']
        else:
            if args[1] in VALID_NUMBERS:
                number = int(args[1])
            else:
                return config.RESPONSES['dice_error']
    elif isinstance(message, str):
        if message in VALID_NUMBERS:
            number = int(message)
        elif message in config.STRING_NUMBERS:
            number = config.STRING_CONVERSION[message]
        elif message in DICE_NUMBERS:
            number = DICE_CONVERSION[message]
        elif message == "moneta" or message == "testa o croce":
            number = 2
        elif message == "dado":
            number = 6
        else:
            return (config.RESPONSES['dice_error'])
        
    else:
        return config.RESPONSES['generic_error']  

    if number == 2:
        return (config.TEMPLATES['dices'].format(result=random.choice([config.COIN['head'], config.COIN['tail']])))
    else:
        return (config.TEMPLATES['dices'].format(result=random.randint(1, number)))