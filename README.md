# Cross Media Consolidator: Podcast, Blog and Notes Summary

A small Python experiment that reads several text files, such as a podcast transcript, blog text, and meeting notes, then asks an LLM to consolidate them into one Markdown executive summary organised by theme.

Full write-up: https://muhammadrauf.com/cross-media-summarizer-python/

## Scope, read first

This is a multi source text summarizer, not a multimodal ingestion tool. It does not transcribe audio, watch video, read images, parse PDFs, or fetch URLs. Every source must already be a UTF-8 text file. Without the OpenAI package it prints a fixed mock remote work summary and exits zero. Without an API key it prints a short mock and also exits zero. Check the output before trusting a run.

## Features

- Command line loading of one or more text files
- Source labelled prompt block for each loaded file
- Theme based synthesis prompt asking for agreements, disagreements, and unique context
- Markdown executive summary printed to the terminal
- Sample podcast, blog, and notes files included

## Installation

```bash
git clone https://github.com/muhammadrauf786/Cross-Media-Information-Consolidator.git
cd Cross-Media-Information-Consolidator
pip install -r requirements.txt
python src/summarizer_agent.py --files podcast.txt blog.txt notes.txt
```

Set OPENAI_API_KEY in your environment for a real model call. Python 3.9 or newer. Keep base filenames unique across folders, because sources are stored by base filename only.

## Testing

```bash
python -m unittest discover -s tests -v
```

One import test exists and passed on 2026-12-27. The command line was also run with the three sample files, a missing file, duplicate base filenames, and an invalid UTF-8 file. Live model synthesis was not verified in that check because the OpenAI package was unavailable.

## Limitations

- Text only input: no transcription, PDF parsing, image reading, URL fetching, or metadata handling
- Duplicate base filenames silently overwrite earlier sources
- Missing or undecodable files are skipped and the run can still exit zero with fewer sources
- Missing package or key returns mock text under a success banner
- Model errors are returned as summary text and still exit zero
- No chunking, token counting, deduplication, citations, or source traceability
- Source text is pasted into the prompt, so prompt injection in a source is not isolated
- Hardcoded older model, unpinned openai dependency, mixed old and new client setup, no timeout or retry
- Reply capped at 500 tokens and printed only, with no saved report or audit trail

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Source identity, loud failure, citations, and conflicting source tests are the highest value first fixes.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related LLM and AI automation work: https://muhammadrauf.com/ai-solutions/
