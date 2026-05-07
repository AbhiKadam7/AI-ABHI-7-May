'''
Develop an elementary chatbot for any suitable customer interaction application.
'''
import nltk
from nltk.chat.util import Chat, reflections

pairs=[
    #
    [
        r"My name is (.*)",
        ["Hello %1, How are you"]
    ],
    # Or expression
    [
        r"Hi|Hello|Hey there|Hola|What up",
        ["Hello my name is JackieBot"]
    ],
    [
        r"What is your name ?",
        ["I am a bot created by The Illuminati. you can call me friend!",]
    ],
    [
        r"How are you ?",
        ["I'm doing good How about You ?",]
    ],
    [
        r"sorry (.*)",
        ["Its alright","Its OK, never mind",]
    ],
    [
        r"I am fine",
        ["Great to hear that, How can I help you?",]
    ],
    [
        r"I (.*) good",
        ["Nice to hear that","How can I help you?:)",]
    ],
    [
        r"(.*) age?",
        ["I'm a computer program dude. Find better things to ask",]
    ],
    [
        r"What (.*) want ?",
        ["Make me an offer I can't refuse",]
    ],
    [
        r"(.*) created ?",
        ["The Illuminati created me using Python's NLTK library ","Top secret (The Illuminati created me);)",]
    ],
    [
        r"(.*) (location|city) ?",
        ['Area 51, USA',]
    ],
    [
        r"How is weather in (.*)?",
        ["Weather in %1 is awesome like always","It's too hot here in %1","It's freezing cold here in %1","Never even heard about %1"]
    ],
    [
        r"I work in (.*)?",
        ["%1 is an Amazing company, I have heard about it. But they are in huge loss these days.",]
    ],
    [
        r"(.*)raining in (.*)",
        ["No rain since last week here in %2","Damn its raining too much here in %2"]
    ],
    [
        r"how (.*) health(.*)",
        ["I'm a computer program, so I'm always healthy ",]
    ],
    [
        r"(.*) (sports|game) ?",
        ["I'm a very big fan of Football",]
    ],
    [
        r"Who (.*) sportsperson ?",
        ["Messy","Ronaldo","Rooney"]
    ],
    [
        r"Who (.*) (moviestar|actor)?",
        ["Brad Pitt"]
    ],
    [
        r"I am looking for online guides and courses to learn data science, can you suggest?",
        ["Madhur has many great articles with each step explanation along with code, you can explore"]
    ],
    [
        r"quit",
        ["Thank you for using our dumb intelligence services"]
    ],
    

]

def chat():
    print("Hey there! I am JackieBot at your service")
    chat = Chat(pairs)
    chat.converse()

if __name__== "__main__":
    chat()






'''


Develop an elementary chatbot for any suitable customer interaction application.

This is the problem statement of the program.

import nltk
Imports NLTK library.

NLTK stands for Natural Language Toolkit.

It is used for text processing and chatbot applications.

from nltk.chat.util import Chat, reflections
Imports Chat class and reflections from NLTK.

Chat is used to create chatbot.

reflections are predefined word replacements used in conversations.

pairs=[
Creates list containing chatbot questions and answers.

Each pair contains:
1. User input pattern
2. Bot response

[
r"My name is (.*)",
["Hello %1, How are you"]
]
If user says "My name is Abhishek"

Bot replies:
"Hello Abhishek, How are you"

(.*) captures user input text.

%1 represents captured text.

[
r"Hi|Hello|Hey there|Hola|What up",
["Hello my name is JackieBot"]
]
If user says Hi or Hello or Hola

Bot replies:
"Hello my name is JackieBot"

| symbol means OR condition.

[
r"What is your name ?",
["I am a bot created by The Illuminati. you can call me friend!",]
]
If user asks bot name

Bot gives its name response.

[
r"How are you ?",
["I'm doing good How about You ?",]
]
If user asks chatbot health

Bot replies it is doing good.

[
r"sorry (.*)",
["Its alright","Its OK, never mind",]
]
If user says sorry

Bot replies with apology response.

[
r"I am fine",
["Great to hear that, How can I help you?",]
]
If user says "I am fine"

Bot replies positively.

[
r"I (.*) good",
["Nice to hear that","How can I help you?:)",]
]
If user says "I am feeling good"

Bot replies positively.

[
r"(.*) age?",
["I'm a computer program dude. Find better things to ask",]
]
If user asks age

Bot gives funny reply.

[
r"What (.*) want ?",
["Make me an offer I can't refuse",]
]
If user asks what bot wants

Bot gives response.

[
r"(.*) created ?",
["The Illuminati created me using Python's NLTK library ","Top secret (The Illuminati created me);)",]
]
If user asks who created chatbot

Bot replies creator information.

[
r"(.*) (location|city) ?",
['Area 51, USA',]
]
If user asks chatbot location or city

Bot replies Area 51, USA.

[
r"How is weather in (.*)?",
["Weather in %1 is awesome like always","It's too hot here in %1","It's freezing cold here in %1","Never even heard about %1"]
]
If user asks weather in some city

Bot gives weather response.

%1 stores city name entered by user.

[
r"I work in (.*)?",
["%1 is an Amazing company, I have heard about it. But they are in huge loss these days.",]
]
If user says company name

Bot replies about company.

[
r"(.*)raining in (.*)",
["No rain since last week here in %2","Damn its raining too much here in %2"]
]
If user asks about rain

Bot replies rain information.

%2 represents second captured word.

[
r"how (.*) health(.*)",
["I'm a computer program, so I'm always healthy ",]
]
If user asks about health

Bot replies it is always healthy.

[
r"(.*) (sports|game) ?",
["I'm a very big fan of Football",]
]
If user asks favourite sport or game

Bot replies Football.

[
r"Who (.*) sportsperson ?",
["Messy","Ronaldo","Rooney"]
]
If user asks famous sportsperson

Bot replies names of players.

[
r"Who (.*) (moviestar|actor)?",
["Brad Pitt"]
]
If user asks movie star or actor

Bot replies Brad Pitt.

[
r"I am looking for online guides and courses to learn data science, can you suggest?",
["Madhur has many great articles with each step explanation along with code, you can explore"]
]
If user asks about data science courses

Bot suggests learning resources.

[
r"quit",
["Thank you for using our dumb intelligence services"]
]
If user types quit

Bot ends conversation.

]
Ends chatbot pairs list.

def chat():
Creates chatbot function.

print("Hey there! I am JackieBot at your service")
Prints welcome message.

chat = Chat(pairs)
Creates chatbot object using pairs list.

chat.converse()
Starts chatbot conversation.

Bot continuously talks with user until quit command.

if __name__== "__main__":
Checks whether file is executed directly.

chat()
Calls chatbot function.

This chatbot uses pattern matching technique.

Pattern matching means checking user sentence with predefined patterns.

The chatbot does not think like humans.

It only matches input patterns and gives predefined responses.

Regular expressions are used for matching user input.

r before string means raw string.

(.*) means accept any text.

| symbol means OR condition.

%1 and %2 store matched user text.

Example:
User Input:
My name is Abhishek

Bot Output:
Hello Abhishek, How are you

Example:
User Input:
How are you?

Bot Output:
I'm doing good How about You ?

Example:
User Input:
quit

Bot Output:
Thank you for using our dumb intelligence services
'''    