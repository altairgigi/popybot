#intents linked to functions
INTENTS = {
    "dices": "dices",
    "greet": "greeting",
    "memo": "memo",
    "news": "news",
    "weather": "weather",
    "?": "unknown"
}

#default responses
RESPONSES = {
    "start": "PRONTI!",
    "help": "Ciao! Io sono PoPyBot, il tuo assistente virtuale Telegram scritto interamente in Python!\n"
            "Attualmente, posso dirti il meteo (es. 'che tempo fa a Roma?'), darti le ultime notizie (es. 'quali sono le ultime notizie?') e ricordarti le cose (es. 'ricordami di fare la spesa domani alle 11') in maniera completamente autonoma.\n"
            "\nSe lo imposti con il comando '/set_digest orario luogo', farò un riepilogo giornaliero all'orario scelto con il meteo del luogo selezionato.\n"
            "Inoltre, con il comando '/set_routine \"titolo\" orario', puoi impostare promemoria quotidiani.\n"
            "\nInfine, per richieste più complesse, posso chiedere aiuto al mio cervello di riserva ospitato su Ollama (se configurato).\n"
            "Dimmi pure cosa ti serve e cercherò di aiutarti come posso!\n"
            "\nQui di seguito una lista di tutti i comandi disponibili:\n"
            "\n/start"
            "\n/help"
            "\n/status"
            "\n/memos"
            "\n/clean_memos"
            "\n/delete_memo [numero]"
            "\n/routines"
            "\n/clean_routines"
            "\n/delete_routine [numero]"
            "\n/set_digest [orario] [luogo]"
            "\n/set_routine [\"titolo\"] [orario]"
            "\n\nSe vuoi sapere di più su un comando scrivi /help ['comando']",
    "unknown_replies": [
        "6 7",
        "C'hai detto?",
        "'Nche senso, scusa?"
    ],
    "greeting": ", come posso aiutarti?",
    "dice_error": "Questo dado non esiste! Assicurati di usare solo '2', '4', '6', '8', '10', '12', '20' o '100'",
    "digest_error": "Errore! Assicurati di scrivere 'orario' e 'luogo' dopo il comando e che l'orario sia in formato 'HH:MM'!",
    "digest_set": "Riepilogo impostato!",
    "routine_error": "Errore! Assicurati di scrivere 'titolo' e 'orario' dopo il comando, che il titolo sia tra doppi apici e che l'orario sia in formato 'HH:MM'!",
    "routine_set": "Routine impostata!",
    "reply_memos": "Ecco i tuoi promemoria:\n",
    "reply_routines": "Ecco le tue routine:\n",
    "empty_memos": "La lista dei promemoria è vuota!",
    "empty_routines": "La lista delle routine è vuota!",
    "clean_memos": "La lista dei promemoria è stata svuotata!",
    "clean_routines": "La lista delle routine è stata svuotata!",
    "delete_memo": "Il promemoria è stato eliminato!",
    "delete_routine": "La routine è stata eliminata!",
    "missing_memo": "Non mi ha detto cosa devo ricordarti.",
    "missing_city": "Non sono riuscito a controllare il meteo! Controlla di aver scritto bene il nome della città.",
    "news_error": "Non sono riuscito a trovare notizie!", 
    "voice_issue": "Non ho capito cosa hai detto, puoi ripetere?",
    "voice_connection_issue": "In questo momento ho problemi a connettermi al servizio di trascrizione.",
    "generic_error": "Errore. Qualcosa è andato storto"
}

#templates for replies
TEMPLATES = {
    "weather_report": "Questo è il tempo a <b>{location}</b>:\n"
                      "{condition}\n"
                      "<b>{temperature}°C</b>",
    "forecast_header": "Questo è il tempo a <b>{location}</b> nei prossimi giorni:\n",
    "forecast_report": "<b>{date}</b>:\n"
                       "{condition}\n"
                       "Massima: <b>{temp_max}°C</b>\n"
                       "Minima: <b>{temp_min}°C</b>",
    "memo_save": "Fatto! Ho annotato '{title}' alle {time} il {date}.",
    "memo_alert": "<b>PROMEMORIA!</b>\n\n"
                  "Non scordarti di <b><i>{memo}</i></b>!",
    "dices": "È uscito... {result}!",
    "digest_memo_none": "Non hai promemoria oggi!\n",
    "digest_memo_intro": "I tuoi promemoria di oggi:\n",
    "digest_report": "{intro}, ecco il tuo riepilogo giornaliero!\n\n{weather}\n\n{memo}\n{news}",
    "news_report": "Ecco le ultime notizie:\n{news}",
    "news_feed": "<b>{title}</b>\n<i>{description}</i>\nPubblicato il {date}\n<a href='{link}'><b>Link</b></a>\n",
    "status_report": "<b>PoPyBot</b> V2.6\nRunning on <i>{os}</i>:\n"
                    "<b>CPU</b>: {cpu_load}%\t<b>RAM</b>: {ram_load}%\n"
                    "<b>Up</b>: {upload}Mb\t<b>Down</b>: {download}Mb\n"
                    "<b>Batt</b>: {battery}\t<b>Temp</b>: {temperature}\n"
                    "<b>Uptime</b>: {uptime}"
}

#help messages
HELP = {
    "'start'": "/start\nAvvia il bot",
    "'help'": "/help\nMostra il messaggio di presentazione e aiuto",
    "'status'": "/status\nMostra informazioni sul dispositivo come sistema operativo, temperatura, uptime, etc",
    "'memos'": "/memos\nMostra la lista dei promemoria ordinati per data e ora",
    "'clean_memos'": "/clean_memos\nSvuota la lista dei promemoria",
    "'delete_memo'": "/delete_memo [numero]\nCancella il promemoria [numero] in base alla posizione nella lista",
    "'routines'": "/routines\nMostra la lista delle routine ordinate per ora",
    "'clean_routines'": "/clean_routines\nSvuota la lista delle routine",
    "'delete_routine'": "/delete_routine [numero]\nCancella la routine [numero] in base alla posizione nella lista",
    "'set_digest'": "/set_digest [orario] [luogo]\nImposta il riepilogo giornaliero all'[orario] specificato con il meteo del [luogo] scelto",
    "'set_routine'": "/set_routine [\"titolo\"] [orario]\nImposta una routine all'[orario] specificato. Il titolo va tra \"\"",
}

#default greetings
GREETINGS = {
    "generic": "Ciao",
    "morning": "Buongiorno",
    "afternoon": "Buon pomeriggio",
    "evening": "Buonasera"
}

#dices module
COIN = {
    "head": "testa",
    "tail": "croce"
}

STRING_NUMBERS = ["due", "quattro", "sei", "otto", "dieci", "dodici", "venti", "cento"]

STRING_CONVERSION = {
    "due": 2, 
    "quattro": 4, 
    "sei": 6, 
    "otto": 8, 
    "dieci": 10, 
    "dodici": 12, 
    "venti": 20, 
    "cento": 100
}

#default temp audio files
AUDIO_PATH = {
    "ogg_path": "audio/voice.ogg",
    "wav_path": "audio/voice.wav"
}

#idiomatic translation
TRANSLATIONS = {
    "it": {
        "idiomatic_times": {
            "all'una": "alle 13:00",
            "l'una": "alle 13:00",
            "a mezzogiorno": "alle 12:00",
            "a mezzanotte": "alle 00:00"
        },
        "idiomatic_dates": {
            "dopodomani": "fra 2 giorni"
        },
        "removables": ["di", "a", "verso", "per"]
    }
}

#prefixes lists
MEMO_PREFIX_LIST = [
    "ricordami di ", 
    "ricordami che ", 
    "crea un promemoria ", 
    "crea una nota ", 
    "scrivi un promemoria ", 
    "scrivi una nota ", 
    "mi ricordi di ", 
    "mi ricodi che ",
    "annota di ",
    "annotami che "
]

NEWS_PREFIX_LIST = [ 
    "a", 
    "da",
]

WEATHER_PREFIX_LIST = [
    "di", 
    "a", 
    "per", 
    "su"
]

GENERIC_PREFIX_LIST = [
    "a",
    "al",
    "alle",
    "il",
    "tra",
    "fra",
    "verso",
    "le",
    "per",
    "di"
]

#regex patterns
ARTICLES = r"\b(un|una|uno)"
PREPOSITIONS = r"\b(il|tra|fra|per)"
PREFIX_PATTERN = r"(?:\b(?:" + "|".join(GENERIC_PREFIX_LIST) + r")\b\s*)*"
MEMO_PATTERN = r".*?\b(?:" + "|".join(MEMO_PREFIX_LIST) + r"\b)"
NEWS_PATTERN = r"\b(" + "|".join(NEWS_PREFIX_LIST) + r")\s+([a-z\s]+)"
DICES_PATTERN = r"\b(?:d(?:2|4|6|8|10|12|20|100)|testa(?:\s*,\s*|\s+)o(?:\s*,\s*|\s+)croce|2|4|6|8|10|12|20|100|due|quattro|sei|otto|dieci|dodici|venti|cento|moneta|dado)\b"
TIME_PATTERN = PREFIX_PATTERN + r"(?:a|alle|le)?\s(\d{1,2})(?::(\d{2}))?"
WEATHER_PATTERN = r"\b(" + "|".join(WEATHER_PREFIX_LIST) + r")\s+([a-z\s]+)"

#default values
DATABASE_NAME = "memo_data.db"
MODEL_DATA = "src/model.tflite"
META_DATA = "src/metadata.json"
DEFAULT_HOUR = "09"
DEFAULT_MINUTES = "00"
DIGEST_NEWS = 3
REPORT_NEWS = 5
LANG = "it"
LANGUAGE = "it_IT"
WEATHER_SERVICE_URL = "https://api.weatherapi.com/v1/current.json"
FORECAST_SERVICE_URL = "https://api.weatherapi.com/v1/forecast.json"
NEWS_OUTLET_URL = "https://www.ansa.it/sito/ansait_rss.xml"
SYSTEM_PROMPT = "Sei un assistente utile e diretto. Rispondi sempre in italiano in massimo 2 o 3 frasi brevi, senza dilungarti."