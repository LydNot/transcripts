#!/usr/bin/env python3
"""
Podcast Transcription Tool
Transcribes MP3 files using OpenAI's Whisper model
"""

import os
import sys
import argparse
import whisper
from pathlib import Path
from datetime import datetime
from tqdm import tqdm
import json


class PodcastTranscriber:
    """Handles transcription of podcast audio files"""
    
    def __init__(self, model_size="base", output_dir="transcripts", language=None):
        """
        Initialize the transcriber
        
        Args:
            model_size: Whisper model size (tiny, base, small, medium, large)
            output_dir: Directory to save transcripts
            language: Language code (e.g., 'en' for English), None for auto-detect
        """
        self.model_size = model_size
        self.output_dir = Path(output_dir)
        self.language = language
        self.model = None
        
        # Create output directory
        self.output_dir.mkdir(exist_ok=True)
        
        print(f"🎙️  Podcast Transcription Tool")
        print(f"Model: {model_size}")
        print(f"Output: {self.output_dir}")
        if language:
            print(f"Language: {language}")
        print()
    
    def load_model(self):
        """Load the Whisper model"""
        if self.model is None:
            print(f"📥 Loading Whisper {self.model_size} model...")
            self.model = whisper.load_model(self.model_size)
            print("✅ Model loaded!\n")
    
    def transcribe_file(self, audio_path):
        """
        Transcribe a single audio file
        
        Args:
            audio_path: Path to the audio file
            
        Returns:
            Dictionary with transcription results
        """
        self.load_model()
        
        audio_path = Path(audio_path)
        print(f"🎧 Transcribing: {audio_path.name}")
        
        # Transcribe
        options = {
            "fp16": False,  # Use FP32 for better compatibility
            "verbose": False
        }
        
        if self.language:
            options["language"] = self.language
        
        result = self.model.transcribe(str(audio_path), **options)
        
        return result
    
    def format_transcript(self, result, include_timestamps=True):
        """
        Format the transcript nicely
        
        Args:
            result: Whisper transcription result
            include_timestamps: Whether to include timestamps
            
        Returns:
            Formatted transcript string
        """
        lines = []
        
        if include_timestamps and "segments" in result:
            for segment in result["segments"]:
                start = self._format_timestamp(segment["start"])
                end = self._format_timestamp(segment["end"])
                text = segment["text"].strip()
                lines.append(f"[{start} -> {end}] {text}")
        else:
            # Just the clean text
            lines.append(result["text"].strip())
        
        return "\n".join(lines)
    
    def _format_timestamp(self, seconds):
        """Convert seconds to HH:MM:SS format"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        
        if hours > 0:
            return f"{hours:02d}:{minutes:02d}:{secs:02d}"
        else:
            return f"{minutes:02d}:{secs:02d}"
    
    def save_transcript(self, audio_path, result, formats=["txt", "json"]):
        """
        Save transcript in multiple formats
        
        Args:
            audio_path: Original audio file path
            result: Whisper transcription result
            formats: List of formats to save (txt, json, srt)
        """
        audio_path = Path(audio_path)
        base_name = audio_path.stem
        
        # Save plain text with timestamps
        if "txt" in formats:
            txt_path = self.output_dir / f"{base_name}.txt"
            with open(txt_path, "w", encoding="utf-8") as f:
                f.write(f"Transcript: {audio_path.name}\n")
                f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 80 + "\n\n")
                f.write(self.format_transcript(result, include_timestamps=True))
                f.write("\n\n" + "=" * 80 + "\n")
                f.write("CLEAN TRANSCRIPT (no timestamps):\n\n")
                f.write(self.format_transcript(result, include_timestamps=False))
            print(f"💾 Saved: {txt_path}")
        
        # Save JSON with full details
        if "json" in formats:
            json_path = self.output_dir / f"{base_name}.json"
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump({
                    "audio_file": audio_path.name,
                    "language": result.get("language", "unknown"),
                    "text": result["text"],
                    "segments": result.get("segments", []),
                    "generated": datetime.now().isoformat()
                }, f, indent=2, ensure_ascii=False)
            print(f"💾 Saved: {json_path}")
        
        # Save SRT subtitle format
        if "srt" in formats:
            srt_path = self.output_dir / f"{base_name}.srt"
            with open(srt_path, "w", encoding="utf-8") as f:
                if "segments" in result:
                    for i, segment in enumerate(result["segments"], 1):
                        start = self._format_srt_timestamp(segment["start"])
                        end = self._format_srt_timestamp(segment["end"])
                        text = segment["text"].strip()
                        f.write(f"{i}\n{start} --> {end}\n{text}\n\n")
            print(f"💾 Saved: {srt_path}")
    
    def _format_srt_timestamp(self, seconds):
        """Convert seconds to SRT timestamp format (HH:MM:SS,mmm)"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"
    
    def transcribe_folder(self, folder_path, formats=["txt", "json"]):
        """
        Transcribe all MP3 files in a folder
        
        Args:
            folder_path: Path to folder containing MP3 files
            formats: Output formats to save
        """
        folder_path = Path(folder_path)
        
        # Find all MP3 files
        mp3_files = list(folder_path.glob("*.mp3")) + list(folder_path.glob("*.MP3"))
        
        if not mp3_files:
            print(f"❌ No MP3 files found in {folder_path}")
            return
        
        print(f"📂 Found {len(mp3_files)} MP3 file(s)\n")
        
        # Process each file
        for i, mp3_file in enumerate(mp3_files, 1):
            print(f"[{i}/{len(mp3_files)}] Processing: {mp3_file.name}")
            
            try:
                result = self.transcribe_file(mp3_file)
                self.save_transcript(mp3_file, result, formats=formats)
                print("✅ Done!\n")
            except Exception as e:
                print(f"❌ Error transcribing {mp3_file.name}: {e}\n")
                continue
        
        print(f"🎉 All done! Transcripts saved to: {self.output_dir.absolute()}")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Transcribe podcast MP3 files using OpenAI Whisper",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Transcribe all MP3s in a folder
  python transcribe.py /path/to/podcasts

  # Use a larger model for better accuracy
  python transcribe.py /path/to/podcasts --model medium

  # Specify language and output directory
  python transcribe.py /path/to/podcasts --language en --output my_transcripts

  # Save in multiple formats
  python transcribe.py /path/to/podcasts --formats txt json srt

Model sizes (tiny < base < small < medium < large):
  - tiny: Fastest, least accurate (~1GB RAM)
  - base: Good balance (~1GB RAM) [DEFAULT]
  - small: Better accuracy (~2GB RAM)
  - medium: High accuracy (~5GB RAM)
  - large: Best accuracy (~10GB RAM)
        """
    )
    
    parser.add_argument(
        "folder",
        help="Folder containing MP3 files to transcribe"
    )
    
    parser.add_argument(
        "--model",
        choices=["tiny", "base", "small", "medium", "large"],
        default="base",
        help="Whisper model size (default: base)"
    )
    
    parser.add_argument(
        "--output",
        default="transcripts",
        help="Output directory for transcripts (default: transcripts)"
    )
    
    parser.add_argument(
        "--language",
        help="Language code (e.g., 'en' for English). Auto-detect if not specified"
    )
    
    parser.add_argument(
        "--formats",
        nargs="+",
        choices=["txt", "json", "srt"],
        default=["txt", "json"],
        help="Output formats (default: txt json)"
    )
    
    args = parser.parse_args()
    
    # Validate folder exists
    if not Path(args.folder).exists():
        print(f"❌ Error: Folder not found: {args.folder}")
        sys.exit(1)
    
    # Create transcriber and process folder
    transcriber = PodcastTranscriber(
        model_size=args.model,
        output_dir=args.output,
        language=args.language
    )
    
    transcriber.transcribe_folder(args.folder, formats=args.formats)


if __name__ == "__main__":
    main()

