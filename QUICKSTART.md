# ⚡ Quick Start Guide

Get transcribing in 3 minutes!

## Step 1: Install Dependencies (2 minutes)

```bash
# Quick install
pip install -r requirements.txt

# OR use the setup script (recommended)
./setup.sh
```

## Step 2: Run Your First Transcription (30 seconds)

```bash
# Put your MP3 files in a folder, then:
python transcribe.py /path/to/your/podcasts
```

That's it! 🎉

## Step 3: Get Your Transcripts

Your transcripts will be in the `transcripts/` folder:

```bash
# View them
ls transcripts/

# Read a transcript
cat transcripts/your_podcast.txt
```

## Need Better Quality?

Use a larger model:

```bash
python transcribe.py /path/to/podcasts --model medium
```

## Common Commands

```bash
# Basic transcription
python transcribe.py ~/Downloads/podcasts

# High quality transcription
python transcribe.py ~/Downloads/podcasts --model medium

# Save only clean text (no JSON)
python transcribe.py ~/Downloads/podcasts --formats txt

# Transcribe in Spanish
python transcribe.py ~/Downloads/podcasts --language es

# Custom output folder
python transcribe.py ~/Downloads/podcasts --output my_transcripts
```

## What Happens on First Run?

The first time you run the tool:
1. Downloads the Whisper model (~100-500MB, one-time)
2. Transcribes your files
3. Saves beautiful transcripts

## Output Example

**your_podcast.txt**:
```
Transcript: my_podcast_episode.mp3
Generated: 2025-11-04 10:30:00
================================================================================

[00:00 -> 00:05] Welcome to today's episode about AI transcription.
[00:05 -> 00:12] This technology has really changed how we work with audio.

================================================================================
CLEAN TRANSCRIPT (no timestamps):

Welcome to today's episode about AI transcription. This technology has 
really changed how we work with audio.
```

## Tips

- 💡 First run downloads the model (be patient!)
- 📁 Process multiple files at once by putting them in one folder
- ⚡ Use `--model tiny` for quick tests
- 🎯 Use `--model medium` for important transcripts
- 🌍 Specify language with `--language en` (faster than auto-detect)

## Need Help?

```bash
python transcribe.py --help
```

Or check the full [README.md](README.md) for detailed documentation.

---

**Happy transcribing! 🎙️**

