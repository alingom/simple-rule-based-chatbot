import random
import re
import json

class SupportBot:
    negative_res = ("no","nope","nay","not a chance","sorry")
    exit_commands = ("quit","pause","exit","goodbye","bye","farewell")

    def __init__(self):
        with open('responses.json', 'r') as f:
            self.responses_data = json.load(f)
        self.support_responses = {
            'ask_about_product': r'.*\s*product.*',
            'technical_support': r'.*technical.*support.*',
            'about_returns': r'.*\s*returnpolicy.*',
            'general_query': r'.*how.*help.*'
        }


    def greet(self):
        self.name = input("Hello! Welcome to our customer support. What's your name?\n")
        will_help = input(f"Hi {self.name}, how can I assist you today?\n")
        if will_help in self.negative_res:
            print("Alright have a great day !")
            return
        self.chat()

    def make_exit(self, reply):
        for command in self.exit_commands:
            if command in reply:
                print("Thanks for reaching out. Have a great day !")
                return True
            return False

    def chat(self):
        reply = input("Please, tell me your query: ").lower()
        while not self.make_exit(reply):
            reply = input(self.match_reply(reply))

    def match_reply(self, reply):
        for intent, regex_pattern in self.support_responses.items():
            found_match = re.search(regex_pattern, reply)
            if found_match and intent == 'ask_about_product':
                return self.ask_about_product()
            elif found_match and intent == 'technical_support':
                return self.technical_support()
            elif found_match and intent == 'about_returns':
                return self.about_returns()
            elif found_match and intent == 'general_query':
                return self.general_query()
        return self.no_match_intent()

    def ask_about_product(self):
        return random.choice(self.responses_data['ask_about_product'])

    def technical_support(self):
        return random.choice(self.responses_data['technical_support'])

    def about_returns(self):
        return random.choice(self.responses_data['about_returns'])    

    def general_query(self):
        return random.choice(self.responses_data['general_query'])

    def no_match_intent(self):
        return random.choice(self.responses_data['no_match_intent'])

bot = SupportBot()
bot.greet()
