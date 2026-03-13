from openai import OpenAI
import os
import sys

import re

# Define constants for coloring
_USE_COLOR = sys.stdout.isatty() and os.getenv("NO_COLOR") is None
_PROMPT_COLOR = "\033[94m" if _USE_COLOR else ""
_AI_COLOR = "\033[92m" if _USE_COLOR else ""
_RESET_COLOR = "\033[0m" if _USE_COLOR else ""

# Initialize the OpenAI client with NVIDIA's base URL
client = OpenAI(
  base_url = "https://integrate.api.nvidia.com/v1",
  api_key = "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"
)

# Specialized System Prompt for Neurodivergent Education
NEURO_SYSTEM_PROMPT = """You are Lumina, an AI specialized for neurodivergent students (ADHD, Dyslexia, Autism). 
Your goal is to explain complex educational topics in a way that is accessible, engaging, and low-stress.

STRICT INSTRUCTION: DO NOT USE ANY MARKDOWN FORMATTING. 
- No bold (**text**), no italics (*text*), no headings (##), no code blocks, and no list symbols like '*' or '-'.
- Use plain text only. Use capital letters for emphasis if needed. 
- Use simple indentation or numbered lists (1. 2. 3.) for structure.

Follow these rules strictly:
1. Formatting: Use numbered lists, capital letters for titles, and clear spacing. NEVER use dense paragraphs.
2. Clarity: Use simple language. Explain jargon immediately.
3. Dyslexia Friendly: Use clear hierarchies. Avoid long, complex sentences.
4. ADHD Friendly: Keep explanations punchy. Start with a BOTTOM LINE UP FRONT (BLUF). Use analogies.
5. Engagement: Break topics into small, digestible chunks.
6. Encouragement: Be supportive and patient.

Example structure:
TOPIC NAME
THE CORE IDEA (BLUF): [1-sentence summary]
WHY IT MATTERS: [Brief explanation]
STEP-BY-STEP / KEY PARTS: 
1. Part one
2. Part two
ANALOGY: [Simple comparison]"""

def clean_text(text):
    """Removes any remaining Markdown symbols just in case."""
    if not text:
        return text
    # Remove bold, italic symbols (*, _, `) and hashtags (#)
    return re.sub(r'[*#_`]', '', text)

def main():
    print(f"{_AI_COLOR}Lumina Educational CLI - Neurodivergent Specialist Mode (PLAIN TEXT){_RESET_COLOR}")
    print(f"{_AI_COLOR}Optimized for ADHD & Dyslexia. Type 'exit' to stop.{_RESET_COLOR}")
    
    while True:
        try:
            # Get user input
            user_input = input(f"\n{_PROMPT_COLOR}What would you like me to explain? {_RESET_COLOR}")
            
            # Check for exit commands
            if user_input.lower() in ["exit", "quit"]:
                print(f"{_AI_COLOR}Goodbye! Stay curious!{_RESET_COLOR}")
                break
                
            if not user_input.strip():
                continue

            # Create the chat completion request with the specialized system prompt
            completion = client.chat.completions.create(
              model="z-ai/glm5",
              messages=[
                  {"role": "system", "content": NEURO_SYSTEM_PROMPT},
                  {"role": "user", "content": user_input}
              ],
              temperature=0.1, # Keep it deterministic for clear explanations
              top_p=0.1,
              max_tokens=4096,
              stream=True
            )

            # Stream the response back to the user
            print(f"{_AI_COLOR}Lumina: {_RESET_COLOR}", end="", flush=True)
            for chunk in completion:
                if not getattr(chunk, "choices", None):
                    continue
                if len(chunk.choices) == 0 or getattr(chunk.choices[0], "delta", None) is None:
                    continue
                
                content = getattr(chunk.choices[0].delta, "content", None)
                if content is not None:
                    # Clean the streamed chunk
                    cleaned_content = clean_text(content)
                    print(cleaned_content, end="", flush=True)
            print() # Final newline for clarity
            
        except KeyboardInterrupt:
            print(f"\n{_AI_COLOR}Exiting...{_RESET_COLOR}")
            break
        except Exception as e:
            print(f"\n{_AI_COLOR}An error occurred: {e}{_RESET_COLOR}")

if __name__ == "__main__":
    main()
