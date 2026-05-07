'''
Implement any one of the following Expert System 
I. Information management
II. Hospitals and medical facilities
III. Help desks management
IV. Employee performance evaluation
V. Stock market trading
VI. Airline scheduling and cargo schedules
'''
class ExpertSystem:
    def __init__(self):
        self.facts = {}
        self.rules = {}

    def add_fact(self, fact, value):
        self.facts[fact] = value

    def add_rule(self, rule, condition):
        self.rules[rule] = condition

    def infer(self):
        for rule, condition in self.rules.items():
            if all(self.facts.get(fact) == value for fact, value in condition.items()):
                return rule
        return "No matching rule found"

# Example usage
expert = ExpertSystem()

# Define facts
expert.add_fact("sunny", True)
expert.add_fact("rainy", False)

# Define rules
expert.add_rule("play tennis", {"sunny": True})
expert.add_rule("stay indoors", {"rainy": True})

# Infer decision based on facts
decision = expert.infer()
print("Decision:", decision)





'''

Implement any one of the following Expert System 
I. Information management
II. Hospitals and medical facilities
III. Help desks management
IV. Employee performance evaluation
V. Stock market trading
VI. Airline scheduling and cargo schedules

This is the problem statement of the program.

class ExpertSystem:
Creates ExpertSystem class.

Class is used to group variables and functions together.

def __init__(self):
Constructor function of class.

Constructor runs automatically when object is created.

self.facts = {}
Creates empty dictionary to store facts.

Facts are known information given to system.

Example:
sunny = True

self.rules = {}
Creates empty dictionary to store rules.

Rules are conditions and decisions used by expert system.

def add_fact(self, fact, value):
Creates function to add facts.

fact represents fact name.

value represents fact value.

self.facts[fact] = value
Stores fact and value into facts dictionary.

Example:
{"sunny": True}

def add_rule(self, rule, condition):
Creates function to add rules.

rule represents final decision.

condition represents condition needed for rule.

self.rules[rule] = condition
Stores rule and condition into rules dictionary.

Example:
{
"play tennis": {"sunny": True}
}

def infer(self):
Creates inference function.

Inference means making decision using facts and rules.

for rule, condition in self.rules.items():
Loop checks all rules one by one.

rule stores decision name.

condition stores rule condition.

if all(self.facts.get(fact) == value for fact, value in condition.items()):
Checks whether all conditions match facts.

all() returns True only if every condition is satisfied.

self.facts.get(fact)
Gets value of fact from facts dictionary.

fact represents fact name.

value represents expected value.

condition.items()
Returns all conditions of rule.

return rule
Returns matching decision rule.

return "No matching rule found"
Returns message if no rule matches.

expert = ExpertSystem()
Creates object of ExpertSystem class.

Object name is expert.

expert.add_fact("sunny", True)
Adds fact that weather is sunny.

"sunny" is fact name.

True means sunny condition is true.

expert.add_fact("rainy", False)
Adds fact that weather is not rainy.

expert.add_rule("play tennis", {"sunny": True})
Adds rule:
If sunny is True then decision is play tennis.

expert.add_rule("stay indoors", {"rainy": True})
Adds rule:
If rainy is True then decision is stay indoors.

decision = expert.infer()
Calls inference function to make decision.

System checks all rules using current facts.

print("Decision:", decision)
Prints final decision.

Output:
Decision: play tennis

Because:
sunny = True
matches condition:
{"sunny": True}

Expert System is an AI system that makes decisions using facts and rules.

Facts are known information.

Rules are predefined conditions.

Inference engine checks rules and facts to make decision.

This program uses rule-based expert system.

Rule-based system means decisions are made using IF-THEN conditions.

Example:
IF sunny = True
THEN play tennis

Example:
IF rainy = True
THEN stay indoors

The system behaves like a simple human expert.

Flow of Program:
Create Expert System → Add Facts → Add Rules → Check Conditions → Make Decision → Print Output

'''