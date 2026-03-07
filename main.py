import os
import sys
from openai import OpenAI

def summarize_text(text, max_length=150):
    """
    Summarize the given text using OpenAI's GPT model.

    Args:
        text (str): The text to summarize
        max_length (int): Maximum length of the summary in words

    Returns:
        str: The summarized text
    """
    # Initialize the OpenAI client
    client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

    if not client.api_key:
        raise ValueError("Please set the OPENAI_API_KEY environment variable")

    try:
        # Create the prompt for summarization
        prompt = f"Please summarize the following text in about {max_length} words or less:\n\n{text}"

        # Make the API call
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",  # You can change this to gpt-4 for better quality
            messages=[
                {"role": "system", "content": "You are a helpful assistant that summarizes text concisely."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,  # Adjust based on desired summary length
            temperature=0.3  # Lower temperature for more consistent summaries
        )

        # Extract the summary from the response
        summary = response.choices[0].message.content.strip()

        return summary

    except Exception as e:
        return f"Error occurred while summarizing: {str(e)}"

def main():
    """
    Main function to handle user input and generate summaries.
    """
    print("Text Summarizer using OpenAI")
    print("=" * 40)

    # Check if API key is set
    if not os.getenv('OPENAI_API_KEY'):
        print("Error: OPENAI_API_KEY environment variable is not set.")
        print("Please set it using: export OPENAI_API_KEY='your-api-key-here'")
        print("Or on Windows: set OPENAI_API_KEY=your-api-key-here")
        sys.exit(1)

    # Get input text
    if len(sys.argv) > 1:
        # If text is provided as command line arguments
        input_text = ' '.join(sys.argv[1:])
    else:
        # Interactive mode
        print("Enter the text you want to summarize (press Ctrl+D or Ctrl+Z+Enter to finish):")
        try:
            input_text = sys.stdin.read().strip()
        except KeyboardInterrupt:
            print("\nOperation cancelled.")
            sys.exit(0)

    if not input_text:
        print("No text provided. Please provide some text to summarize.")
        sys.exit(1)

    print("\nOriginal text length:", len(input_text), "characters")
    print("Summarizing...")

    # Generate summary
    summary = summarize_text(input_text)

    print("\nSummary:")
    print("-" * 20)
    print(summary)

if __name__ == "__main__":
    main()
