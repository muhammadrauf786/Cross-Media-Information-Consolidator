import argparse
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def synthesize_sources(sources: dict) -> str:
    if not openai:
        return "# Mock Executive Summary\n\n- Remote work saves money on offices.\n- Productivity is up, but collaboration is down.\n[Requires openai]"
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "# Mock Executive Summary\n\n[Requires OPENAI_API_KEY]"

    openai.api_key = api_key
    
    combined_text = ""
    for filename, content in sources.items():
        combined_text += f"\n--- Source: {filename} ---\n{content}\n"
    
    sys_prompt = """You are an Executive Information Synthesizer.
I will provide you with text from multiple different sources (e.g., transcripts, blogs, notes).
Your task is to consolidate this information into a single, cohesive Executive Summary.
Organize the summary by OVERARCHING THEMES, not by source.
Highlight where sources agree, disagree, or provide unique context."""
    
    user_prompt = f"Here are the sources:\n{combined_text}\n\nPlease generate the Executive Summary in Markdown:"
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=500
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {e}"

def main():
    parser = argparse.ArgumentParser(description="Multi-Format Summarizer")
    parser.add_argument("--files", nargs='+', required=True, help="List of text files to synthesize")
    args = parser.parse_args()

    sources = {}
    for filepath in args.files:
        if not os.path.exists(filepath):
            print(f"[!] Warning: File '{filepath}' not found. Skipping.")
            continue
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                sources[os.path.basename(filepath)] = f.read()
        except Exception as e:
            print(f"[!] Error reading '{filepath}': {e}")
            
    if not sources:
        print("Error: No valid files loaded.")
        sys.exit(1)
        
    print(f"[*] Loaded {len(sources)} source files. Synthesizing...\n")
    
    summary = synthesize_sources(sources)
    
    print("==================================================")
    print("             EXECUTIVE SUMMARY")
    print("==================================================")
    print(summary)

if __name__ == "__main__":
    main()
