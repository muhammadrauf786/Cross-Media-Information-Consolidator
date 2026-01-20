# Multi-Format Summarizer (Cross Media Information Consolidator)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This agent takes inputs from multiple, disparate sources (e.g., a podcast transcript, a blog post, and meeting notes) and consolidates them into a single, cohesive Executive Summary. It is designed to find common threads and summarize information by topic rather than by source.

## Features
- **Multi-Source Ingestion:** Capable of reading several text files at once.
- **Cross-Media Synthesis:** The LLM cross-references the sources to identify overarching themes.
- **Structured Output:** Produces a clean Markdown report perfect for executive briefs.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the agent by providing multiple text files:
```bash
python src/summarizer_agent.py --files transcript.txt blog.txt notes.txt
```
