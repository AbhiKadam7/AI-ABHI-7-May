
'''
Develop an elementary chatbot for any suitable customer interaction application.
'''




import nltk
from nltk.chat.util import Chat, reflections

pairs = [

    [
        r"My name is (.+)",
        ["Hello %1, How are you?"]
    ],

    [
        r"Hi|Hello|Hey there|Hola|What up",
        ["Hello my name is JackieBot"]
    ],

    [
        r"What is your name ?",
        ["I am a bot created by The Illuminati. You can call me friend!"]
    ],

    [
        r"How are you ?",
        ["I'm doing good. How about you?"]
    ],

    [
        r"sorry (.*)",
        ["It's alright", "It's OK, never mind"]
    ],

    [
        r"I am fine",
        ["Great to hear that! How can I help you?"]
    ],

    [
        r"I (.*) good",
        ["Nice to hear that", "How can I help you? :)"]
    ],

    [
        r"(.*) age?",
        ["I'm a computer program. Find better things to ask."]
    ],

    [
        r"What (.*) want ?",
        ["Make me an offer I can't refuse"]
    ],

    [
        r"(.*) created ?",
        ["The Illuminati created me using Python's NLTK library", "Top secret ;)"]
    ],

    [
        r"(.*) (location|city) ?",
        ["Area 51, USA"]
    ],

    [
        r"How is weather in (.*)?",
        ["Weather in %1 is awesome", "It's too hot in %1", "It's freezing in %1"]
    ],

    [
        r"I work in (.*)",
        ["%1 sounds like a great company!"]
    ],

    [
        r"(.*) raining in (.*)",
        ["No rain recently in %2", "It's raining heavily in %2"]
    ],

    [
        r"how (.*) health(.*)",
        ["I'm a computer program, so always healthy!"]
    ],

    [
        r"(.*) (sports|game) ?",
        ["I'm a big fan of football"]
    ],

    [
        r"Who (.*) sportsperson ?",
        ["Messi", "Ronaldo", "Rooney"]
    ],

    [
        r"Who (.*) (moviestar|actor)?",
        ["Brad Pitt"]
    ],

    [
        r"I am looking for online guides and courses to learn data science",
        ["You can explore many great tutorials online with step-by-step code."]
    ],

    [
        r"([A-Za-z]+)",
        ["Nice to meet you %1!"]
    ],

    [
        r"quit",
        ["Thank you for using our chatbot. Goodbye!"]
    ],

    [
        r"(.*)",
        ["Sorry, I didn't understand that. Can you rephrase?"]
    ]

]


def chat():
    print("Hey there! I am JackieBot at your service")
    chatbot = Chat(pairs, reflections)
    chatbot.converse()


if __name__ == "__main__":
    chat()