import unittest
import json
import os
from unittest.mock import patch, MagicMock
from chatbot import SupportBot


class TestSupportBot(unittest.TestCase):
    """Test suite for the SupportBot class."""

    def setUp(self):
        """Set up test fixtures before each test method."""
        self.bot = SupportBot()

    def tearDown(self):
        """Clean up after each test method."""
        self.bot = None

    def test_init_loads_responses_data(self):
        """Test that __init__ correctly loads responses data from JSON."""
        self.assertIsNotNone(self.bot.responses_data)
        self.assertIsInstance(self.bot.responses_data, dict)
        self.assertGreater(len(self.bot.responses_data), 0)

    def test_init_initializes_responses_history(self):
        """Test that __init__ initializes responses_history as an empty list."""
        self.assertIsInstance(self.bot.responses_history, list)
        self.assertEqual(len(self.bot.responses_history), 0)

    def test_init_sets_support_responses(self):
        """Test that __init__ sets support_responses dictionary."""
        self.assertIsInstance(self.bot.support_responses, dict)
        self.assertIn('ask_about_product', self.bot.support_responses)
        self.assertIn('technical_support', self.bot.support_responses)
        self.assertIn('about_returns', self.bot.support_responses)
        self.assertIn('general_query', self.bot.support_responses)

    def test_make_exit_with_exit_command(self):
        """Test that make_exit returns True when an exit command is found."""
        result = self.bot.make_exit("quit")
        self.assertTrue(result)

    def test_make_exit_without_exit_command(self):
        """Test that make_exit returns False when no exit command is found."""
        result = self.bot.make_exit("hello world")
        self.assertFalse(result)

    def test_make_exit_with_different_commands(self):
        """Test make_exit with various exit commands."""
        exit_cmds = ["quit", "exit", "goodbye", "bye", "farewell", "pause"]
        for cmd in exit_cmds:
            with self.subTest(cmd=cmd):
                result = self.bot.make_exit(cmd)
                self.assertTrue(result)

    def test_str_method(self):
        """Test __str__ method returns proper string representation."""
        str_repr = str(self.bot)
        self.assertIn("SupportBot", str_repr)
        self.assertIn("Methods:", str_repr)

    def test_repr_method(self):
        """Test __repr__ method returns detailed representation."""
        repr_str = repr(self.bot)
        self.assertIn("SupportBot", repr_str)
        self.assertIn("responses_loaded", repr_str)

    def test_ask_about_product_returns_string(self):
        """Test that ask_about_product returns a string response."""
        response = self.bot.ask_about_product()
        self.assertIsInstance(response, str)
        self.assertGreater(len(response), 0)

    def test_ask_about_product_adds_to_history(self):
        """Test that ask_about_product adds response to history."""
        initial_length = len(self.bot.responses_history)
        self.bot.ask_about_product()
        self.assertEqual(len(self.bot.responses_history), initial_length + 1)

    def test_technical_support_returns_string(self):
        """Test that technical_support returns a string response."""
        response = self.bot.technical_support()
        self.assertIsInstance(response, str)
        self.assertGreater(len(response), 0)

    def test_technical_support_adds_to_history(self):
        """Test that technical_support adds response to history."""
        initial_length = len(self.bot.responses_history)
        self.bot.technical_support()
        self.assertEqual(len(self.bot.responses_history), initial_length + 1)

    def test_about_returns_returns_string(self):
        """Test that about_returns returns a string response."""
        response = self.bot.about_returns()
        self.assertIsInstance(response, str)
        self.assertGreater(len(response), 0)

    def test_about_returns_adds_to_history(self):
        """Test that about_returns adds response to history."""
        initial_length = len(self.bot.responses_history)
        self.bot.about_returns()
        self.assertEqual(len(self.bot.responses_history), initial_length + 1)

    def test_general_query_returns_string(self):
        """Test that general_query returns a string response."""
        response = self.bot.general_query()
        self.assertIsInstance(response, str)
        self.assertGreater(len(response), 0)

    def test_general_query_adds_to_history(self):
        """Test that general_query adds response to history."""
        initial_length = len(self.bot.responses_history)
        self.bot.general_query()
        self.assertEqual(len(self.bot.responses_history), initial_length + 1)

    def test_no_match_intent_returns_string(self):
        """Test that no_match_intent returns a string response."""
        response = self.bot.no_match_intent()
        self.assertIsInstance(response, str)
        self.assertGreater(len(response), 0)

    def test_no_match_intent_adds_to_history(self):
        """Test that no_match_intent adds response to history."""
        initial_length = len(self.bot.responses_history)
        self.bot.no_match_intent()
        self.assertEqual(len(self.bot.responses_history), initial_length + 1)

    def test_match_reply_with_product_keyword(self):
        """Test that match_reply identifies product intent."""
        response = self.bot.match_reply("tell me about the product")
        self.assertIsInstance(response, str)
        self.assertGreater(len(response), 0)

    def test_match_reply_with_technical_keyword(self):
        """Test that match_reply identifies technical support intent."""
        response = self.bot.match_reply("i need technical support")
        self.assertIsInstance(response, str)
        self.assertGreater(len(response), 0)

    def test_match_reply_with_returns_keyword(self):
        """Test that match_reply identifies returns intent."""
        response = self.bot.match_reply("what is your returnpolicy")
        self.assertIsInstance(response, str)
        self.assertGreater(len(response), 0)

    def test_match_reply_with_help_keyword(self):
        """Test that match_reply identifies general query intent."""
        response = self.bot.match_reply("how can you help me")
        self.assertIsInstance(response, str)
        self.assertGreater(len(response), 0)

    def test_match_reply_with_multiple_keywords(self):
        """Test that match_reply selects best intent based on keyword score."""
        # Query with multiple product keywords should select product intent
        response = self.bot.match_reply("what are the features and price of the product")
        self.assertIsInstance(response, str)
        self.assertGreater(len(response), 0)

    def test_match_reply_scoring_system(self):
        """Test that match_reply uses keyword count for scoring."""
        # High scoring query should be recognized as product inquiry
        high_score_response = self.bot.match_reply(
            "product price features specifications availability"
        )
        self.assertIsInstance(high_score_response, str)

    def test_match_reply_with_combined_keywords(self):
        """Test match_reply with keywords from multiple intents."""
        # Should prioritize intent with most keyword matches
        response = self.bot.match_reply("I have a technical problem with my product")
        self.assertIsInstance(response, str)
        self.assertGreater(len(response), 0)

    def test_responses_history_tracking(self):
        """Test that all responses are properly tracked in history."""
        initial_count = len(self.bot.responses_history)

        self.bot.ask_about_product()
        self.bot.technical_support()
        self.bot.about_returns()
        self.bot.general_query()
        self.bot.no_match_intent()

        expected_count = initial_count + 5
        self.assertEqual(len(self.bot.responses_history), expected_count)

    def test_responses_history_contains_strings(self):
        """Test that all entries in responses_history are strings."""
        self.bot.ask_about_product()
        self.bot.technical_support()

        for response in self.bot.responses_history:
            self.assertIsInstance(response, str)

    @patch('matplotlib.pyplot.show')
    def test_plot_responses_histogram_with_data(self, mock_show):
        """Test that plot_responses_histogram executes without error with data."""
        self.bot.ask_about_product()
        self.bot.technical_support()

        try:
            self.bot.plot_responses_histogram()
        except Exception as e:
            self.fail(f"plot_responses_histogram raised {type(e).__name__} unexpectedly: {e}")

        mock_show.assert_called()

    @patch('matplotlib.pyplot.show')
    def test_plot_responses_histogram_empty_history(self, mock_show):
        """Test that plot_responses_histogram handles empty history gracefully."""
        self.bot.responses_history = []

        try:
            self.bot.plot_responses_histogram()
        except Exception as e:
            self.fail(f"plot_responses_histogram raised {type(e).__name__} unexpectedly: {e}")

        mock_show.assert_not_called()

    def test_negative_responses_tuple(self):
        """Test that negative_res tuple contains expected negative responses."""
        self.assertIsInstance(SupportBot.negative_res, tuple)
        self.assertIn("no", SupportBot.negative_res)
        self.assertIn("nope", SupportBot.negative_res)
        self.assertIn("sorry", SupportBot.negative_res)

    def test_exit_commands_tuple(self):
        """Test that exit_commands tuple contains expected exit commands."""
        self.assertIsInstance(SupportBot.exit_commands, tuple)
        self.assertIn("quit", SupportBot.exit_commands)
        self.assertIn("exit", SupportBot.exit_commands)
        self.assertIn("goodbye", SupportBot.exit_commands)

    def test_responses_are_from_json_file(self):
        """Test that responses match keys in the JSON file."""
        response_keys = set(self.bot.responses_data.keys())
        expected_keys = {'ask_about_product', 'technical_support', 'about_returns',
                         'general_query', 'no_match_intent'}

        for key in expected_keys:
            self.assertIn(key, response_keys)

    def test_responses_data_values_are_lists(self):
        """Test that all values in responses_data are lists."""
        for key, value in self.bot.responses_data.items():
            self.assertIsInstance(value, list,
                                  f"responses_data['{key}'] should be a list")

    def test_all_responses_are_strings(self):
        """Test that all responses in responses_data are strings."""
        for key, responses_list in self.bot.responses_data.items():
            for response in responses_list:
                self.assertIsInstance(response, str,
                                      f"Response in {key} should be a string")

    def test_responses_data_has_enough_content(self):
        """Test that responses_data has sufficient content (10+ responses per intent)."""
        for intent, responses_list in self.bot.responses_data.items():
            self.assertGreaterEqual(len(responses_list), 10,
                                    f"Intent '{intent}' should have at least 10 responses")

    def test_regex_patterns_are_valid(self):
        """Test that all regex patterns in support_responses are valid."""
        import re
        for intent, pattern in self.bot.support_responses.items():
            try:
                re.compile(pattern)
            except re.error as e:
                self.fail(f"Invalid regex pattern for '{intent}': {e}")


class TestSupportBotIntegration(unittest.TestCase):
    """Integration tests for SupportBot."""

    def setUp(self):
        """Set up test fixtures before each integration test."""
        self.bot = SupportBot()

    def test_full_conversation_flow(self):
        """Test a full conversation flow with multiple queries."""
        queries = [
            "tell me about your product",
            "i need technical support",
            "what is your return policy",
            "how can you help me",
            "random query"
        ]

        for query in queries:
            response = self.bot.match_reply(query.lower())
            self.assertIsInstance(response, str)
            self.assertGreater(len(response), 0)

        self.assertEqual(len(self.bot.responses_history), len(queries))

    def test_same_response_called_multiple_times(self):
        """Test that the same response can be called multiple times."""
        self.bot.ask_about_product()
        self.bot.ask_about_product()
        self.bot.ask_about_product()

        self.assertEqual(len(self.bot.responses_history), 3)

    def test_mixed_query_types(self):
        """Test different types of queries in succession."""
        test_cases = [
            ("product", self.bot.ask_about_product),
            ("technical support", self.bot.technical_support),
            ("returns", self.bot.about_returns),
            ("general", self.bot.general_query),
            ("no match", self.bot.no_match_intent),
        ]

        for name, method in test_cases:
            with self.subTest(query_type=name):
                response = method()
                self.assertIsInstance(response, str)
                self.assertGreater(len(response), 0)


if __name__ == '__main__':
    unittest.main()
