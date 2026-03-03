import telebot

import webbrowser

bot = telebot.TeleBot("8560306178:AAHwGPsILxo2bIPfBn2RajiNfC0_DdIcw9g")


@bot.message_handler(commands=['site'])
def site(message):
   bot.reply_to(message,f'https://yandex.ru/maps/org/machete/118822125923?si=h1919y8r1e27jf3907xh5ukj14')
    


@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, f'Привет, чем могу помочь? {message.from_user.first_name}')
 
@bot.message_handler(commands=['help'])
def send_welcome(message):
    bot.reply_to(message, "@barbershopmachete , +79629341717")

@bot.message_handler(commands=['chanel'])
def send_welcome(message):
    bot.reply_to(message, "@machete_barbershop")
    
    
@bot.message_handler(commands=['info'])
def send_welcome(message):
    bot.reply_to(message, "https://barbershopmachete.webnode.ru/")    


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)



bot.infinity_polling(none_stop=True)

