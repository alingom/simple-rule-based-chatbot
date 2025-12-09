import random
import re
import json
import matplotlib.pyplot as plt
from collections import Counter

class SupportBot:
    negative_res = ("no","nope","nay","not a chance","sorry")
    exit_commands = ("quit","pause","exit","goodbye","bye","farewell")

    def __init__(self):
        try:
            with open('responses.json', 'r', encoding='utf-8') as f:
                self.responses_data = json.load(f)
        except FileNotFoundError:
            print("Error: The file 'responses.json' was not found.")
            exit(1)
        except json.JSONDecodeError:
            print("Error: The file 'responses.json' is not valid JSON.")
            exit(1)
        except Exception as e:
            print(f"Error loading file: {e}")
            exit(1)
        
        self.support_responses = {
            'ask_about_product': r'.*\s*product.*',
            'technical_support': r'.*technical.*support.*',
            'about_returns': r'.*\s*returnpolicy.*',
            'general_query': r'.*how.*help.*'
        }
        self.responses_history = []


    def greet(self):
        try:
            self.name = input("Hello! Welcome to our customer support. What's your name?\n")
            will_help = input(f"Hi {self.name}, how can I assist you today?\n")
            if will_help in self.negative_res:
                print("Alright have a great day !")
                return
            self.chat()
        except KeyboardInterrupt:
            print("\nThank you for using our support. Goodbye!")
        except Exception as e:
            print(f"An error occurred: {e}")

    def make_exit(self, reply):
        for command in self.exit_commands:
            if command in reply:
                print("Thanks for reaching out. Have a great day !")
                return True
            return False

    def __str__(self):
        methods = [method for method in dir(self) if callable(getattr(self, method)) and not method.startswith('_')]
        return f"SupportBot\nMethods: {', '.join(methods)}"

    def __repr__(self):
        return f"SupportBot(responses_loaded={len(self.responses_data) if self.responses_data else 0})"

    def chat(self):
        try:
            reply = input("Please, tell me your query: ").lower()
            while not self.make_exit(reply):
                reply = input(self.match_reply(reply))
        except KeyboardInterrupt:
            print("\nThank you for reaching out. Have a great day !")
        except Exception as e:
            print(f"An error occurred during chat: {e}")

    def match_reply(self, reply):
        try:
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
        except Exception as e:
            print(f"Error during matching: {e}")
            return self.no_match_intent()

    def ask_about_product(self):
        try:
            response = random.choice(self.responses_data['ask_about_product'])
            self.responses_history.append(response)
            return response
        except (KeyError, IndexError) as e:
            print(f"Error: Missing data for 'ask_about_product'. {e}")
            return "Sorry, an error occurred.\n"

    def technical_support(self):
        try:
            response = random.choice(self.responses_data['technical_support'])
            self.responses_history.append(response)
            return response
        except (KeyError, IndexError) as e:
            print(f"Error: Missing data for 'technical_support'. {e}")
            return "Sorry, an error occurred.\n"

    def about_returns(self):
        try:
            response = random.choice(self.responses_data['about_returns'])
            self.responses_history.append(response)
            return response
        except (KeyError, IndexError) as e:
            print(f"Error: Missing data for 'about_returns'. {e}")
            return "Sorry, an error occurred.\n"    

    def general_query(self):
        try:
            response = random.choice(self.responses_data['general_query'])
            self.responses_history.append(response)
            return response
        except (KeyError, IndexError) as e:
            print(f"Error: Missing data for 'general_query'. {e}")
            return "Sorry, an error occurred.\n"

    def no_match_intent(self):
        try:
            response = random.choice(self.responses_data['no_match_intent'])
            self.responses_history.append(response)
            return response
        except (KeyError, IndexError) as e:
            print(f"Error: Missing data for 'no_match_intent'. {e}")
            return "Sorry, an error occurred.\n"

    def plot_responses_histogram(self):
        try:
            if not self.responses_history:
                print("No responses to display. The history is empty.")
                return
            
            response_counts = Counter(self.responses_history)
            responses = [resp.strip() for resp in response_counts.keys()]
            counts = list(response_counts.values())
            
            plt.figure(figsize=(12, 6))
            plt.bar(range(len(responses)), counts, color='skyblue', edgecolor='navy')
            plt.xlabel('Responses', fontsize=12)
            plt.ylabel('Number of Times', fontsize=12)
            plt.title('Histogram of Bot Responses', fontsize=14, fontweight='bold')
            plt.xticks(range(len(responses)), [f"Response {i+1}" for i in range(len(responses))], rotation=45)
            plt.tight_layout()
            
            for i, count in enumerate(counts):
                plt.text(i, count + 0.1, str(count), ha='center', va='bottom')
            
            plt.show()
        except Exception as e:
            print(f"Error generating histogram: {e}")

bot = SupportBot()
try:
    bot.greet()
    bot.plot_responses_histogram()
except Exception as e:
    print(f"Fatal error: {e}")
    exit(1)
