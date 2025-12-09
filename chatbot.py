import random
import re
import json
import matplotlib.pyplot as plt
from collections import Counter


class SupportBot:
    """A customer support chatbot that responds to user queries based on intent matching."""

    negative_res = ("no", "nope", "nay", "not a chance", "sorry")
    exit_commands = ("quit", "pause", "exit", "goodbye", "bye", "farewell")

    def __init__(self):
        """
        Initialize the SupportBot by loading response data from a JSON file.

        Raises:
            SystemExit: If the responses.json file is not found or is invalid JSON.
        """
        try:
            with open('responses.json', 'r', encoding='utf-8') as f:
                self.responses_data = json.load(f)
            # assert isinstance(self.responses_data, dict), "responses_data must be a dictionary"
            # assert len(self.responses_data) > 0, "responses_data must not be empty"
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
        # assert isinstance(self.responses_history, list), "responses_history must be a list"


    def greet(self):
        """
        Greet the user and ask if they need assistance.

        If the user declines help, the conversation ends. Otherwise, the chat begins.
        """
        try:
            self.name = input("Hello! Welcome to our customer support. What's your name?\n")
            # assert isinstance(self.name, str) and len(self.name) > 0, "Name must be a non-empty string"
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
        """
        Check if the user's reply contains an exit command.

        Args:
            reply (str): The user's input message.

        Returns:
            bool: True if an exit command is found, False otherwise.
        """
        # assert isinstance(reply, str), "reply must be a string"
        for command in self.exit_commands:
            if command in reply:
                print("Thanks for reaching out. Have a great day !")
                return True
            return False

    def __str__(self):
        """
        Return a string representation of the SupportBot.

        Returns:
            str: The class name and list of available methods.
        """
        methods = [method for method in dir(self)
                   if callable(getattr(self, method)) and not method.startswith('_')]
        return f"SupportBot\nMethods: {', '.join(methods)}"

    def __repr__(self):
        """
        Return a detailed representation of the SupportBot.

        Returns:
            str: A representation showing the number of responses loaded.
        """
        return f"SupportBot(responses_loaded={len(self.responses_data) if self.responses_data else 0})"

    def chat(self):
        """
        Start the main chat loop where the user can query the chatbot.

        The loop continues until the user enters an exit command.
        """
        try:
            reply = input("Please, tell me your query: ").lower()
            while not self.make_exit(reply):
                reply = input(self.match_reply(reply))
        except KeyboardInterrupt:
            print("\nThank you for reaching out. Have a great day !")
        except Exception as e:
            print(f"An error occurred during chat: {e}")

    def match_reply(self, reply):
        """
        Match user input to an intent and return an appropriate response.

        Args:
            reply (str): The user's input message (lowercased).

        Returns:
            str: A response from the bot based on the matched intent.
        """
        try:
            # assert isinstance(reply, str), "reply must be a string"
            for intent, regex_pattern in self.support_responses.items():
                # assert isinstance(intent, str) and isinstance(regex_pattern, str), "intent and regex_pattern must be strings"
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
        """
        Return a response for product-related inquiries.

        Returns:
            str: A randomly selected response about the product.
        """
        try:
            # assert 'ask_about_product' in self.responses_data, "ask_about_product key not found in responses_data"
            response = random.choice(self.responses_data['ask_about_product'])
            # assert isinstance(response, str), "response must be a string"
            self.responses_history.append(response)
            return response
        except (KeyError, IndexError) as e:
            print(f"Error: Missing data for 'ask_about_product'. {e}")
            return "Sorry, an error occurred.\n"

    def technical_support(self):
        """
        Return a response for technical support requests.

        Returns:
            str: A randomly selected response about technical support.
        """
        try:
            # assert 'technical_support' in self.responses_data, "technical_support key not found in responses_data"
            response = random.choice(self.responses_data['technical_support'])
            # assert isinstance(response, str), "response must be a string"
            self.responses_history.append(response)
            return response
        except (KeyError, IndexError) as e:
            print(f"Error: Missing data for 'technical_support'. {e}")
            return "Sorry, an error occurred.\n"

    def about_returns(self):
        """
        Return a response for return policy inquiries.

        Returns:
            str: A randomly selected response about returns.
        """
        try:
            # assert 'about_returns' in self.responses_data, "about_returns key not found in responses_data"
            response = random.choice(self.responses_data['about_returns'])
            # assert isinstance(response, str), "response must be a string"
            self.responses_history.append(response)
            return response
        except (KeyError, IndexError) as e:
            print(f"Error: Missing data for 'about_returns'. {e}")
            return "Sorry, an error occurred.\n"    

    def general_query(self):
        """
        Return a response for general inquiries.

        Returns:
            str: A randomly selected response for general queries.
        """
        try:
            # assert 'general_query' in self.responses_data, "general_query key not found in responses_data"
            response = random.choice(self.responses_data['general_query'])
            # assert isinstance(response, str), "response must be a string"
            self.responses_history.append(response)
            return response
        except (KeyError, IndexError) as e:
            print(f"Error: Missing data for 'general_query'. {e}")
            return "Sorry, an error occurred.\n"

    def no_match_intent(self):
        """
        Return a response when no intent could be matched.

        Returns:
            str: A randomly selected default response.
        """
        try:
            # assert 'no_match_intent' in self.responses_data, "no_match_intent key not found in responses_data"
            response = random.choice(self.responses_data['no_match_intent'])
            # assert isinstance(response, str), "response must be a string"
            self.responses_history.append(response)
            return response
        except (KeyError, IndexError) as e:
            print(f"Error: Missing data for 'no_match_intent'. {e}")
            return "Sorry, an error occurred.\n"

    def plot_responses_histogram(self):
        """
        Display a histogram of the responses used during the conversation.

        The histogram shows how many times each response was used by the bot.
        The actual response text is displayed on the x-axis.
        """
        try:
            # assert isinstance(self.responses_history, list), "responses_history must be a list"
            if not self.responses_history:
                print("No responses to display. The history is empty.")
                return

            response_counts = Counter(self.responses_history)
            # assert len(response_counts) > 0, "response_counts must not be empty"
            responses = [resp.strip() for resp in response_counts.keys()]
            counts = list(response_counts.values())

            # assert len(responses) == len(counts), "responses and counts must have the same length"

            plt.figure(figsize=(14, 7))
            plt.bar(range(len(responses)), counts, color='skyblue', edgecolor='navy')
            plt.xlabel('Responses', fontsize=12)
            plt.ylabel('Number of Times', fontsize=12)
            plt.title('Histogram of Bot Responses', fontsize=14, fontweight='bold')
            plt.xticks(range(len(responses)), responses, rotation=45, ha='right')
            plt.tight_layout()

            for i, count in enumerate(counts):
                # assert isinstance(count, int) and count > 0, "count must be a positive integer"
                plt.text(i, count + 0.1, str(count), ha='center', va='bottom')

            plt.show()
        except Exception as e:
            print(f"Error generating histogram: {e}")

# Entry point of the application
bot = SupportBot()
try:
    bot.greet()
    bot.plot_responses_histogram()
except Exception as e:
    print(f"Fatal error: {e}")
    exit(1)
