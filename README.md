# SupportBot - Customer Support Chatbot

A Python-based customer support chatbot that responds to user queries using intent matching with regular expressions. The bot supports multiple query types and tracks response history with visualization.

## Features

- **Intent Matching**: Uses regex patterns to identify user intent (product inquiries, technical support, returns, general queries)
- **Response Tracking**: Maintains a history of all responses provided during the conversation
- **Response Visualization**: Generates histograms showing response frequency
- **Error Handling**: Comprehensive try/except blocks and error messages
- **PEP8 Compliant**: Well-formatted code with docstrings
- **Unit Tests**: Complete test suite with unittest framework

## Project Structure

```
final_project/
├── chatbot.py              # Main chatbot implementation
├── responses.json          # Response data for different intents
├── test_chatbot.py         # Unit tests
└── README.md               # This file
```

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Required Packages

```bash
pip install matplotlib
```

## Usage

### Running the Chatbot

To start the chatbot:

```bash
python chatbot.py
```

Or with Python 3:

```bash
python3 chatbot.py
```

### Interactive Example

```
Hello! Welcome to our customer support. What's your name?
John

Hi John, how can I assist you today?
yes

Please, tell me your query: Tell me about your product
Our product is top-notch and has excellent reviews !

Is there anything else you'd like to know ?
I need technical support
Please, visit our technical support page for detailed assistance.

Is there anything else you'd like to know ?
What about returns?
We have a 30-day return policy.

Is there anything else you'd like to know ?
quit
Thanks for reaching out. Have a great day !
```

### Exit Commands

The following commands will end the conversation:
- `quit`
- `exit`
- `bye`
- `goodbye`
- `farewell`
- `pause`

## Running Tests

### Run All Tests

```bash
python -m unittest test_chatbot.py -v
```

### Run Specific Test Class

```bash
python -m unittest test_chatbot.TestSupportBot -v
```

### Run Specific Test Method

```bash
python -m unittest test_chatbot.TestSupportBot.test_init_loads_responses_data -v
```

### Run Tests with Coverage Report

```bash
pip install coverage
python -m coverage run -m unittest test_chatbot.py
python -m coverage report
python -m coverage html
```

### Run Integration Tests Only

```bash
python -m unittest test_chatbot.TestSupportBotIntegration -v
```

## File Descriptions

### chatbot.py

Main implementation of the SupportBot class with the following methods:

- `__init__()`: Initializes the bot and loads responses from JSON
- `greet()`: Welcomes the user and initiates the conversation
- `chat()`: Main conversation loop
- `make_exit()`: Checks if user wants to exit
- `match_reply()`: Matches user input to intent
- `ask_about_product()`: Handles product inquiries
- `technical_support()`: Handles tech support requests
- `about_returns()`: Handles return policy questions
- `general_query()`: Handles general inquiries
- `no_match_intent()`: Provides default response for unmatched queries
- `plot_responses_histogram()`: Visualizes response frequency
- `__str__()`: String representation with methods list
- `__repr__()`: Detailed representation with response count

### responses.json

JSON file containing response templates for each intent:

```json
{
  "ask_about_product": [...],
  "technical_support": [...],
  "about_returns": [...],
  "general_query": [...],
  "no_match_intent": [...]
}
```

### test_chatbot.py

Comprehensive unit test suite with 35+ tests covering:

- **Unit Tests**: Individual method functionality
- **Integration Tests**: Complete conversation flows
- **Edge Cases**: Empty history, invalid inputs, etc.
- **Data Validation**: Type checking and structure verification

## Test Coverage

The test suite includes:

- ✅ Initialization and setup tests
- ✅ Exit command detection tests
- ✅ String representation tests
- ✅ Response generation tests
- ✅ Response history tracking tests
- ✅ Intent matching tests
- ✅ Histogram generation tests
- ✅ Integration tests
- ✅ Data validation tests

## Code Quality

### PEP8 Compliance

The code follows PEP8 style guidelines:

- Proper spacing and indentation
- Clear naming conventions
- Line length optimization
- Docstrings for all methods

### Documentation

All methods include comprehensive docstrings with:

- Description of functionality
- Parameters (Args)
- Return values (Returns)
- Possible exceptions (Raises)

## Useful Commands Summary

### Running the Application

```bash
# Run the chatbot
python chatbot.py

# Run the chatbot with Python 3
python3 chatbot.py
```

### Running Tests

```bash
# Run all tests with verbose output
python -m unittest test_chatbot.py -v

# Run specific test class
python -m unittest test_chatbot.TestSupportBot -v

# Run specific test method
python -m unittest test_chatbot.TestSupportBot.test_make_exit_with_exit_command -v

# Run integration tests only
python -m unittest test_chatbot.TestSupportBotIntegration -v

# Discover and run all tests
python -m unittest discover -v

# Run tests with minimal output
python -m unittest test_chatbot
```

### Testing with Coverage

```bash
# Install coverage tool
pip install coverage

# Run tests and collect coverage
python -m coverage run -m unittest test_chatbot.py

# Display coverage report in terminal
python -m coverage report

# Generate HTML coverage report
python -m coverage html
```

## Intent Patterns

The bot recognizes the following patterns:

| Intent | Pattern | Example |
|--------|---------|---------|
| Product Inquiry | Contains "product" | "Tell me about your product" |
| Technical Support | Contains "technical" AND "support" | "I need technical support" |
| Return Policy | Contains "returnpolicy" | "What's your returnpolicy?" |
| General Query | Contains "how" AND "help" | "How can you help me?" |
| No Match | Anything else | "xyz abc" |

## Features

### Response History Tracking

The bot automatically tracks all responses provided and displays a histogram at the end of the conversation showing response frequency.

### Error Handling

The chatbot includes comprehensive error handling:

- File not found errors for responses.json
- JSON parsing errors
- Regex matching errors
- Empty history handling
- Keyboard interrupt handling (Ctrl+C)

## Requirements

- Python 3.7+
- matplotlib (for visualization)
- unittest (built-in)
- json (built-in)
- re (built-in)
- random (built-in)
- collections (built-in)

## Installation of Dependencies

```bash
# Install matplotlib
pip install matplotlib

# Or install from requirements.txt (if exists)
pip install -r requirements.txt
```

## Examples

### Example Conversation 1

```
Input: "Tell me about your product"
Output: "Our product is top-notch and has excellent reviews !"
```

### Example Conversation 2

```
Input: "I need technical support"
Output: "Please, visit our technical support page for detailed assistance."
```

### Example Conversation 3

```
Input: "What is your returnpolicy"
Output: "We have a 30-day return policy."
```

## Troubleshooting

### Issue: "responses.json not found"

**Solution**: Ensure `responses.json` is in the same directory as `chatbot.py`.

### Issue: "No module named matplotlib"

**Solution**: Install matplotlib using pip:
```bash
pip install matplotlib
```

### Issue: Tests are failing

**Solution**: Ensure both `chatbot.py` and `test_chatbot.py` are in the same directory and run tests with:
```bash
python -m unittest test_chatbot.py -v
```

## Future Enhancements

- Add more sophisticated NLP models
- Support for multiple languages
- Database integration for response management
- Sentiment analysis for user queries
- Machine learning-based intent classification
- Web interface with Flask/Django
- REST API endpoints

## License

This project is open source and available under the MIT License.

## Author

Created as a Programming for AI final project.

## Contact & Support

For issues or questions, please review the test files for usage examples or check the docstrings in chatbot.py.

---

**Last Updated**: December 10, 2025
