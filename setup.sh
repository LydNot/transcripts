#!/bin/bash
# Setup script for Podcast Transcription Tool

echo "🎙️  Setting up Podcast Transcription Tool..."
echo ""

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Found Python: $python_version"

# Create virtual environment (optional but recommended)
read -p "Create a virtual environment? (recommended) [y/N]: " create_venv

if [[ $create_venv =~ ^[Yy]$ ]]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    
    echo "Activating virtual environment..."
    source venv/bin/activate
    
    echo "✓ Virtual environment created and activated"
    echo "  (To activate later, run: source venv/bin/activate)"
fi

echo ""
echo "📦 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "🚀 To get started:"
echo "   python transcribe.py /path/to/your/podcasts"
echo ""
echo "📖 For more options:"
echo "   python transcribe.py --help"
echo ""
echo "💡 First run will download the Whisper model (~100MB-500MB)"
echo ""

