# Text Summarizer

A simple Python application that uses OpenAI's GPT models to summarize text.

## Features

- Summarize long texts into concise summaries
- Uses OpenAI's GPT-3.5-turbo model (can be upgraded to GPT-4)
- Command-line interface with interactive mode
- Configurable summary length

## Prerequisites

- Python 3.7 or higher
- OpenAI API key

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/nabansah/text-summarizer.git
   cd text-summarizer
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Setup

1. Get your OpenAI API key from [OpenAI Platform](https://platform.openai.com/api-keys)

2. Set the API key as an environment variable:

   **On Windows:**
   ```cmd
   set OPENAI_API_KEY=your-api-key-here
   ```

   **On Linux/macOS:**
   ```bash
   export OPENAI_API_KEY=your-api-key-here
   ```

   For permanent setup, add the export command to your shell profile (e.g., `.bashrc`, `.zshrc`).

## Usage

### Command Line Mode

Provide text directly as arguments:
```bash
python main.py "Your long text here that you want to summarize."
```

### Interactive Mode

Run without arguments for interactive input:
```bash
python main.py
```

Then paste or type your text and press Ctrl+D (Linux/macOS) or Ctrl+Z+Enter (Windows) to finish.

### Example

```bash
python main.py "Artificial Intelligence (AI) is a field of computer science that aims to create machines capable of intelligent behavior. It encompasses various subfields including machine learning, natural language processing, computer vision, and robotics. AI systems can learn from data, recognize patterns, make decisions, and even generate creative content. The field has seen rapid advancement in recent years, with applications ranging from virtual assistants like Siri and Alexa to autonomous vehicles and medical diagnosis systems."
```

Output:
```
Original text length: 512 characters
Summarizing...

Summary:
--------------------
AI is a computer science field focused on creating intelligent machines. It includes machine learning, NLP, computer vision, and robotics. AI systems learn from data, recognize patterns, make decisions, and generate content. Recent advancements have led to applications like virtual assistants, autonomous vehicles, and medical diagnosis.
```

## Configuration

You can modify the following in `main.py`:

- **Model**: Change `gpt-3.5-turbo` to `gpt-4` for higher quality summaries (requires GPT-4 access)
- **Max tokens**: Adjust `max_tokens` parameter for longer/shorter summaries
- **Temperature**: Modify `temperature` for more creative (higher) or consistent (lower) summaries

## API Costs

Be aware that using OpenAI's API incurs costs based on token usage. Monitor your usage on the [OpenAI dashboard](https://platform.openai.com/usage).

## License

This project is open source. Please check the license file for details.

##**NOTES**

**max_tokens=300**
What it does: Limits the maximum length of the model's response in tokens (roughly 4 characters per token in English)
Why 300?: Provides enough room for a comprehensive summary (typically 200-250 words) while preventing excessively long outputs
Impact: Shorter summaries use fewer API tokens, reducing costs. You can increase this for longer summaries or decrease for very brief ones

Tried changing to 30 - It give me a sentence of 16 words and sentence was not completed.

**temperature=0.3**
What it does: Controls randomness in the model's output (range: 0.0 to 2.0)
0.0 = Very deterministic, always gives the same response for identical input
1.0 = Balanced creativity (default)
2.0 = Highly creative/random
Why 0.3?: For text summarization, we want consistent, factual summaries rather than creative variations
Impact: Lower values produce more reliable, focused summaries; higher values might introduce more varied but potentially less accurate phrasing

Tried changing to 2.0 - It gave some special characters and random text towards the end of the summary.

**input_text = sys.stdin.read().strip()**

sys.stdin.read(): Reads all input from standard input until EOF (End of File)
.strip(): Removes leading/trailing whitespace from the input
This allows users to paste or type multi-line text

**except KeyboardInterrupt: block**
KeyboardInterrupt: Exception raised when user presses Ctrl+C
Purpose: Provides a clean exit when user wants to cancel input
sys.exit(0): Exits the program with code 0 (success)
Why This Is Needed
Multi-line input: sys.stdin.read() can capture multiple lines of text, unlike input() which only gets one line

Graceful cancellation: Without this, Ctrl+C would cause an ugly error message and traceback

User experience: Gives users control to cancel if they change their mind about entering text
