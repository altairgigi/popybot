import os
import random
import requests
import telebot
import speech_recognition
from dotenv import load_dotenv
from src import engine, digest, dices, greet, memo, news, routine, status, voice, weather
import config

load_dotenv()

TOKEN = os.environ.get("TELEGRAM_TOKEN")
IP = os.environ.get("FALLBACK_DEVICE_IP")
PORT = os.environ.get("FALLBACK_DEVICE_PORT")
MODEL = os.environ.get("LOCAL_MODEL")
URL = f"http://{IP}:{PORT}/api/generate"

bot = telebot.TeleBot(TOKEN)

def process_message(message, user_text):
    user_intent = engine.decode_intent(user_text)

    if user_intent is not None and user_intent != config.INTENTS['?']:
        entities = engine.extract_entities(user_text, user_intent)

        if user_intent == config.INTENTS['greet']:
            bot.send_message(message.chat.id, greet.greet_user() + config.RESPONSES['greeting'])

        elif user_intent == config.INTENTS['memo']:
            title = entities['action']
            time = entities['time']
            date = entities['date']
            bot.send_message(message.chat.id, memo.write_memo(message.chat.id, title, time, date))

        elif user_intent == config.INTENTS['news']:
            location = entities['location']
            bot.send_message(message.chat.id, news.get_news(config.REPORT_NEWS, location), parse_mode="HTML", disable_web_page_preview=True)

        elif user_intent == config.INTENTS['weather']:
            location = entities['location']
            when = entities['date']
            bot.send_message(message.chat.id, weather.get_weather(location, when), parse_mode="HTML")

        elif user_intent == config.INTENTS['dices']:
            number = entities['number']
            bot.send_message(message.chat.id, dices.throw(number), parse_mode="HTML")
    else:
        payload = {
            "model": MODEL,
            "system": config.SYSTEM_PROMPT,
            "prompt": user_text,
            "stream": False,
            "think": False,
            "options": {
                "num_predict": 150,
                "temperature": 0.7
            }
        }

        try:
            response = requests.post(URL, json=payload, timeout=(10, 120))
            if response.status_code == 200:
                result = response.json()
                reply = result.get("response")
                bot.reply_to(message, reply)
                return
            else:
                print(f"Error: status code {response.status_code}!")
        except requests.exceptions.Timeout:
            print("Timeout Error: the fallback device took too long to answer!")
        except requests.exceptions.ConnectionError:
            print("Connection Error: impossible to connect to server!")
        
        replies_list = config.RESPONSES['unknown_replies']
        random_choice = random.choice(replies_list)
        bot.reply_to(message, random_choice)

@bot.message_handler(commands = ['start'])
def welcome(message):
    bot.send_message(message.chat.id, config.RESPONSES['start'])

@bot.message_handler(commands = ['help'])
def help(message):
    args = message.text.split()
    if len(args) == 1: 
        bot.send_message(message.chat.id, config.RESPONSES['help'])
    elif len(args) == 2:
        try:
            help_response = config.HELP[args[1]]
        except KeyError:
            print("Error: this command doesn't exist!")
        else:
            bot.send_message(message.chat.id, help_response)

@bot.message_handler(commands = ['memos'])
def list_memos(message):
    bot.send_message(message.chat.id, memo.read_memos(message.chat.id))

@bot.message_handler(commands = ['clean_memos'])
def clean_memos(message):
    bot.send_message(message.chat.id, memo.clean_memos(message.chat.id))

@bot.message_handler(commands = ['delete_memo'])
def delete_memo(message):
    bot.send_message(message.chat.id, memo.delete_memo(message))

@bot.message_handler(commands = ['dice'])
def delete_memo(message):
    bot.send_message(message.chat.id, dices.throw(message))

@bot.message_handler(commands = ['routines'])
def list_routines(message):
    bot.send_message(message.chat.id, routine.read_routines(message.chat.id))

@bot.message_handler(commands = ['clean_routines'])
def clean_routines(message):
    bot.send_message(message.chat.id, routine.clean_routines(message.chat.id))

@bot.message_handler(commands = ['delete_routine'])
def delete_routine(message):
    bot.send_message(message.chat.id, routine.delete_routine(message))

@bot.message_handler(commands = ['status'])
def show_status(message):
    bot.send_message(message.chat.id, status.get_status(), parse_mode="HTML")

@bot.message_handler(commands = ['set_digest'])
def show_stats(message):
    bot.send_message(message.chat.id, digest.set_digest(message))

@bot.message_handler(commands = ['set_routine'])
def show_stats(message):
    bot.send_message(message.chat.id, routine.set_routine(message))

@bot.message_handler(content_types=['voice'])
def voice_handler(message):
    file_info = bot.get_file(message.voice.file_id)
    raw_audio = bot.download_file(file_info.file_path)

    with open(config.AUDIO_PATH['ogg_path'], "wb") as file:
        file.write(raw_audio)

    try:
        transcribed_text = voice.transcribe_audio(config.AUDIO_PATH['ogg_path'])
        user_text = transcribed_text.lower()    

        process_message(message, user_text)
    except speech_recognition.UnknownValueError:
        bot.send_message(message.chat.id, config.RESPONSES['voice_issue'])
    
    except speech_recognition.RequestError:
        bot.send_message(message.chat.id, config.RESPONSES['voice_connection_issue'])

    finally:   
        try:
            if os.path.exists(config.AUDIO_PATH['ogg_path']):
                os.remove(config.AUDIO_PATH['ogg_path'])
            if os.path.exists(config.AUDIO_PATH['wav_path']):
                os.remove(config.AUDIO_PATH['wav_path'])
        except PermissionError:
            pass

@bot.message_handler(func=lambda message: True)
def message_handler(message):
    user_text = message.text.lower()

    process_message(message, user_text)
