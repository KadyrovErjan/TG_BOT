import qrcode
import telebot
from io import BytesIO

bot_token = '8223700520:AAHhP3Mebk1VVo9NxrzZDv55OA-HilTcj1s'
bot = telebot.TeleBot(bot_token)


@bot.message_handler(commands=['qr'])
def generate_qr(message):
    bot.send_message(message.chat.id, "Отправьте текст для генерации QR-кода")
    bot.register_next_step_handler(message, create_qr)


def create_qr(message):
    text = message.text
    qr = qrcode.make(text)
    buffer = BytesIO()
    qr.save(buffer, format="PNG")
    buffer.seek(0)
    bot.send_photo(message.chat.id, buffer, caption="Вот ваш QR-код!")


bot.polling(none_stop=True)
