import os

DEVS = [
    7360121421
]

API_ID = int(os.getenv("API_ID", "9125531"))

API_HASH = os.getenv("API_HASH", "887d6f66042cd40f30d2614b7b37993b")

BOT_TOKEN = os.getenv("BOT_TOKEN", "7052567342:AAEFJMrMD9sGvUjpPI8k_V7UcnMoC4iYiCE")

OWNER_ID = int(os.getenv("OWNER_ID", "7267482328"))

USER_ID = list(map(int,os.getenv("USER_ID", "7360121421",).split(),))

LOGS_MAKER_UBOT = int(os.getenv("LOGS_MAKER_UBOT", "-1001530477304"))

BLACKLIST_CHAT = list(map(int, os.getenv("BLACKLIST_CHAT", "-1002191898621").split()))

MAX_BOT = int(os.getenv("MAX_BOT", "50"))

COMMAND = os.getenv("COMMAND", ".")
PREFIX = COMMAND.split()

MONGO_URL = os.getenv("MONGO_URL", "mongodb+srv://zyzypy:JHpTHh4i7TAHrshP@cluster0.0pg2ggj.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
