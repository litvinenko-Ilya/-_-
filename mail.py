import telebot
from telebot import types

API_TOKEN = '8682073215:AAFA3fIbI_kN0IphVVwKXxf9YKBjjNDl7Ws'
bot = telebot.TeleBot(API_TOKEN)

quiz_content = [
    {
        "q": "Как называется библиотека, которую мы юзаем для этого бота?",
        "options": ["aiogram", "telebot (pyTelegramBotAPI)", "requests", "telethon"],
        "correct": 1
    },
    {
        "q": "Назови столицу России:",
        "options": ["Питер", "Новосибирск", "Москва", "Екатеринбург"],
        "correct": 2
    },
    {
        "q": "Реши простой пример: 5 + 5 * 5. Сколько получится?",
        "options": ["50", "30", "25", "35"],
        "correct": 1 
    },
    {
        "q": "Когда была основана компания Apple?",
        "options": ["1 апреля 1976 года", "10 июля 1980 года", "4 апреля 1975 года", "1 апреля 1984 года"],
        "correct": 0
    },
    {
        "q": "Какая библиотека на Python отвечает за компьютерное зрение?",
        "options": ["PyGame", "OpenCV", "NumPy", "Pandas"],
        "correct": 1
    },
    {
        "q": "За что отвечает класс Actor в библиотеке pgzero?",
        "options": ["За музыку", "За создание игрового объекта (спрайта)", "За физику частиц", "За работу с базой данных"],
        "correct": 1
    },
    {
        "q": "Какое расширение обычно у файлов на языке Python?",
        "options": [".py", ".pyt", ".python", ".exe"],
        "correct": 0
    }
]

user_stats = {}

@bot.message_handler(commands=['start'])
def start(m):
    uid = m.chat.id
    user_stats[uid] = {'step': 0, 'score': 0}
    
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton(text="Начать викторину ", callback_data="go"))
    
    bot.send_message(uid, "Жми кнопку ниже ", reply_markup=kb)

def ask_question(cid):
    info = user_stats.get(cid)
    if not info:
        bot.send_message(cid, "Напиши /start еще раз")
        return

    curr = info['step']

    if curr < len(quiz_content):
        item = quiz_content[curr]
        kb = types.InlineKeyboardMarkup(row_width=1)
        
        for i, txt in enumerate(item['options']):
            kb.add(types.InlineKeyboardButton(text=txt, callback_data=f"ans_{i}"))
        
        bot.send_message(cid, f"<b>Вопрос №{curr + 1}:</b>\n{item['q']}", reply_markup=kb, parse_mode="HTML")
    else:
        res = info['score']
        bot.send_message(cid, f"🏁 Всё! Твой результат: <b>{res} из {len(quiz_content)}</b>", parse_mode="HTML")
        if cid in user_stats:
            del user_stats[cid]

@bot.callback_query_handler(func=lambda call: True)
def calls_manager(call):
    cid = call.message.chat.id

    if call.data == "go":
        try:
            bot.delete_message(cid, call.message.message_id)
        except: pass
        ask_question(cid)

    elif call.data.startswith("ans_"):
        if cid not in user_stats: return
        
        choice = int(call.data.split('_')[1])
        step = user_stats[cid]['step']
        
        if choice == quiz_content[step]['correct']:
            user_stats[cid]['score'] += 1
            bot.answer_callback_query(call.id, "Верно! ✅")
        else:
            bot.answer_callback_query(call.id, "Неверно! ❌")

        user_stats[cid]['step'] += 1
        
        try:
            bot.delete_message(cid, call.message.message_id)
        except: pass
        
        ask_question(cid)

if __name__ == '__main__':
    print("Бот в сети...")
    bot.infinity_polling()


