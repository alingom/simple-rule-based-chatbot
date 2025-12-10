import random
import re
import json
import matplotlib.pyplot as plt
from collections import Counter


class SupportBot:
    """Customer support chatbot with keyword scoring system for intelligent intent matching."""

    negative_res = ("no", "nope", "nay", "not a chance", "sorry", "don't", "don't help",
                    "nevermind", "later", "not now", "not interested", "not helpful",
                    "no thanks", "no way", "absolutely not", "definitely not")
    exit_commands = ("quit", "pause", "exit", "goodbye", "bye", "farewell")

    def __init__(self):
        """Load responses.json, initialize regex patterns and response history."""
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
            'ask_about_product': r'(product|feature|specification|price|cost|buy|purchase|order|availability)',
            'technical_support': r'(technical|support|help|problem|issue|error|bug|broken|crash|not working)',
            'about_returns': r'(return|refund|exchange|policy|shipping back|money back)',
            'general_query': r'(how|what|when|where|help|assist|support|information|question)'
        }
        self.responses_history = []
        # assert isinstance(self.responses_history, list), "responses_history must be a list"


    def greet(self):
        """Ask for user's name and determine if they want assistance."""
        try:
            self.name = input("Bot: Hello! Welcome to our customer support. What's your name?\n")
            # assert isinstance(self.name, str) and len(self.name) > 0, "Name must be a non-empty string"
            will_help = input(f"Bot: Hi {self.name}, how can I assist you today?\n{self.name}: ")
            if will_help in self.negative_res:
                print("Bot: Alright have a great day !")
                return
            self.chat()
        except KeyboardInterrupt:
            print("\nBot: Thank you for using our support. Goodbye!")
        except Exception as e:
            print(f"Bot: An error occurred: {e}")

    def make_exit(self, reply):
        """Check if reply contains an exit command. Return True/False."""
        # assert isinstance(reply, str), "reply must be a string"
        for command in self.exit_commands:
            if command in reply:
                print("Bot: Thanks for reaching out. Have a great day !")
                return True
        return False

    def __str__(self):
        """Return bot name and list of public methods."""
        methods = [method for method in dir(self)
                   if callable(getattr(self, method)) and not method.startswith('_')]
        return f"SupportBot\nMethods: {', '.join(methods)}"

    def __repr__(self):
        """
        Return a detailed technical representation of the SupportBot.

        Shows how many response templates have been loaded from the JSON file.
        Useful for debugging and verifying that the bot is properly initialized.

        Example:
            >>> bot = SupportBot()
            >>> repr(bot)
            'SupportBot(responses_loaded=5)'

        Returns:
            str: A string showing the bot class and number of loaded responses.
        """
        return f"SupportBot(responses_loaded={len(self.responses_data) if self.responses_data else 0})"

    def chat(self):
        """Start main conversation loop with error handling."""
        try:
            reply = input(f"{self.name}: ").lower()
            while not self.make_exit(reply):
                response = self.match_reply(reply)
                print(f"Bot: {response}", end="")
                reply = input(f"{self.name}: ").lower()
        except KeyboardInterrupt:
            print("\nBot: Thank you for reaching out. Have a great day !")
        except Exception as e:
            print(f"Bot: An error occurred during chat: {e}")

    def match_reply(self, reply):
        """Score user input against 4 intent categories and return best match response."""
        try:
            # assert isinstance(reply, str), "reply must be a string"
            matched_intents = []

            # Score each intent based on keyword matches
            for intent, regex_pattern in self.support_responses.items():
                # assert isinstance(intent, str) and isinstance(regex_pattern, str), "intent and regex_pattern must be strings"
                matches = len(re.findall(regex_pattern, reply))
                if matches > 0:
                    matched_intents.append((intent, matches))

            # Return response from highest scoring intent
            if matched_intents:
                best_intent = max(matched_intents, key=lambda x: x[1])[0]

                if best_intent == 'ask_about_product':
                    return self.ask_about_product()
                elif best_intent == 'technical_support':
                    return self.technical_support()
                elif best_intent == 'about_returns':
                    return self.about_returns()
                elif best_intent == 'general_query':
                    return self.general_query()

            return self.no_match_intent()
        except Exception as e:
            print(f"Error during matching: {e}")
            return self.no_match_intent()

    def ask_about_product(self):
        """Return random product inquiry response and track in history."""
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
        """Return random technical support response and track in history."""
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
        """Return random return/refund policy response and track in history."""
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
        """Return random general support response for catch-all queries."""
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
        """Return random clarification response when input doesn't match any intent."""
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
        Display histogram of response frequency using matplotlib.
        
        Creates a bar chart showing:
        - X-axis: Each unique bot response used during conversation
        - Y-axis: Count of how many times that response was used
        
        Useful for analyzing conversation patterns and which intents were triggered most.
        Handles empty history gracefully by displaying a message instead of crashing.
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

# Entry point of the application (only runs when executed directly, not when imported)
if __name__ == "__main__":
    bot = SupportBot()
    try:
        bot.greet()
        bot.plot_responses_histogram()
    except Exception as e:
        print(f"Fatal error: {e}")
        exit(1)
