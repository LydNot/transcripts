# 📚 Usage Examples

Real-world examples of using the Podcast Transcription Tool.

## Basic Examples

### Example 1: Transcribe a Single Folder

```bash
python transcribe.py ~/Downloads/podcasts
```

**What happens:**
- Finds all MP3 files in `~/Downloads/podcasts`
- Uses the `base` model (good balance of speed and accuracy)
- Saves transcripts to `transcripts/` folder
- Creates both TXT and JSON files

---

### Example 2: High-Quality Transcription

```bash
python transcribe.py ~/podcasts --model medium
```

**When to use:**
- Important interviews or professional content
- Poor audio quality that needs better recognition
- Multiple speakers or accents
- Technical or specialized vocabulary

---

### Example 3: Quick Test Run

```bash
python transcribe.py ~/test_audio --model tiny --formats txt
```

**When to use:**
- Testing the tool for the first time
- Quick preview of content
- Checking if audio files are valid
- Low-resource systems

---

## Advanced Examples

### Example 4: Multilingual Podcast

```bash
# Spanish podcast
python transcribe.py ~/podcasts/spanish --language es

# French podcast
python transcribe.py ~/podcasts/french --language fr

# Let Whisper auto-detect
python transcribe.py ~/podcasts/mixed
```

---

### Example 5: Subtitle Generation

```bash
python transcribe.py ~/video_podcasts --formats srt
```

**Use case:**
- Create subtitles for YouTube videos
- Add captions to podcast videos
- Import into video editing software (Premiere, DaVinci Resolve)

---

### Example 6: Organized Workflow

```bash
# Create organized structure
mkdir -p ~/podcast_projects/interviews/audio
mkdir -p ~/podcast_projects/interviews/transcripts

# Copy MP3s to audio folder
cp *.mp3 ~/podcast_projects/interviews/audio/

# Transcribe with custom output
python transcribe.py \
  ~/podcast_projects/interviews/audio \
  --output ~/podcast_projects/interviews/transcripts \
  --model medium \
  --formats txt json srt
```

---

### Example 7: Batch Processing Multiple Projects

```bash
# Morning run - quick transcripts
python transcribe.py ~/podcasts/2024/january --model base

# Lunch break - medium quality
python transcribe.py ~/podcasts/2024/february --model small

# Overnight - high quality for important content
python transcribe.py ~/podcasts/interviews --model large
```

---

## Real-World Scenarios

### Scenario 1: Podcast Producer

```bash
# New episode just recorded
mkdir -p ~/podcast/episode_142

# Copy the audio file
cp recording.mp3 ~/podcast/episode_142/

# Generate transcript for show notes
python transcribe.py ~/podcast/episode_142 \
  --model medium \
  --language en \
  --formats txt json

# Use the transcript to:
# - Create show notes
# - Generate blog post
# - Extract quotes for social media
# - Create timestamps for chapters
```

---

### Scenario 2: Student/Researcher

```bash
# Research interviews folder
python transcribe.py ~/research/interviews \
  --model medium \
  --output ~/research/transcripts \
  --formats txt json

# Academic lectures
python transcribe.py ~/lectures/fall_2024 \
  --model small \
  --output ~/lectures/transcripts

# Quick voice notes
python transcribe.py ~/voice_notes \
  --model tiny \
  --formats txt
```

---

### Scenario 3: Content Creator

```bash
# YouTube video audio
python transcribe.py ~/youtube/raw_audio \
  --model medium \
  --formats txt srt \
  --output ~/youtube/subtitles

# Use the outputs:
# - TXT: Blog posts, show notes
# - SRT: YouTube captions, video subtitles
```

---

### Scenario 4: Business Meeting Notes

```bash
# Weekly team meetings
python transcribe.py ~/meetings/2024/november \
  --model small \
  --language en \
  --output ~/meetings/transcripts

# Review transcripts for:
# - Action items
# - Key decisions
# - Discussion points
# - Follow-ups
```

---

## Tips & Tricks

### Tip 1: Model Selection Strategy

```bash
# Test with tiny first
python transcribe.py ~/new_audio --model tiny --output test

# Review quality, then run production:
python transcribe.py ~/new_audio --model medium --output production
```

### Tip 2: Folder Organization

```
podcasts/
├── raw_audio/          # Original MP3s
├── transcripts/        # Generated transcripts
│   ├── txt/
│   ├── json/
│   └── srt/
└── processed/          # Transcribed MP3s (moved)
```

```bash
# Transcribe
python transcribe.py podcasts/raw_audio \
  --output podcasts/transcripts

# Move processed files
mv podcasts/raw_audio/*.mp3 podcasts/processed/
```

### Tip 3: Naming Convention

```bash
# Use descriptive folder names
python transcribe.py ~/podcasts/the_daily_show_2024 \
  --output ~/transcripts/the_daily_show_2024

# Or organize by date
python transcribe.py ~/podcasts/2024-11-04 \
  --output ~/transcripts/2024-11-04
```

### Tip 4: Quality vs Speed Table

| Audio Type | Recommended Model | Reason |
|------------|------------------|--------|
| Voice notes | tiny/base | Fast, good enough |
| Casual podcasts | base/small | Balance |
| Professional interviews | medium | Clear, accurate |
| Technical talks | medium/large | Specialized vocab |
| Poor audio quality | medium/large | Better recognition |
| Multiple speakers | medium/large | Speaker clarity |
| Non-English | medium/large | Better language support |

---

## Automation Examples

### Automate with Cron (Linux/Mac)

```bash
# Edit crontab
crontab -e

# Add: Transcribe daily at 2 AM
0 2 * * * cd ~/transcription_tool && python transcribe.py ~/podcasts/daily --model base
```

### Simple Bash Script

```bash
#!/bin/bash
# transcribe_all.sh

PODCAST_DIR="$HOME/Downloads/podcasts"
OUTPUT_DIR="$HOME/Documents/transcripts"
MODEL="medium"

python transcribe.py "$PODCAST_DIR" \
  --model "$MODEL" \
  --output "$OUTPUT_DIR" \
  --formats txt json srt

echo "✅ Transcription complete!"
echo "📂 Check: $OUTPUT_DIR"
```

---

## Troubleshooting Examples

### Example: Audio Format Issues

```bash
# If you have non-MP3 files, convert first:
# Install ffmpeg: brew install ffmpeg (Mac) or apt-get install ffmpeg (Linux)

# Convert WAV to MP3
ffmpeg -i podcast.wav -acodec libmp3lame podcast.mp3

# Then transcribe
python transcribe.py ~/converted_audio
```

### Example: Memory Issues

```bash
# Use smaller model
python transcribe.py ~/large_files --model tiny

# Or process files one at a time
for file in ~/podcasts/*.mp3; do
    python transcribe.py "$(dirname "$file")" --model base
    sleep 5  # Brief pause between files
done
```

---

## More Help

- Basic setup: See [QUICKSTART.md](QUICKSTART.md)
- Full documentation: See [README.md](README.md)
- Get help: `python transcribe.py --help`

---

**Happy transcribing! 🎙️**

