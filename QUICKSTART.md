# Quick Start Guide

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

**Note for macOS:**
```bash
brew install portaudio
```

**Note for Linux:**
```bash
sudo apt-get install portaudio19-dev python3-pyaudio
```

## Usage

### Basic Recording
```bash
python main.py
```
This will:
- Prompt you to press Enter
- Record 2 seconds of audio
- Remove noise
- Classify as yes/no
- Save the audio file
- Store result in SQLite database

### View Statistics
```bash
python main.py --stats
```

### View Recent Responses
```bash
python main.py --recent 10
```

### Custom Recording Duration
```bash
python main.py --duration 3
```

## Example Programmatic Usage

```python
from main import VoiceResponseSystem

# Initialize
system = VoiceResponseSystem()

# Record and classify
result = system.process_voice_response(duration=2)

# Show statistics
system.show_statistics()

# Cleanup
system.cleanup()
```

## Testing the System

1. Make sure you have a microphone connected
2. Run: `python main.py`
3. When prompted, press Enter and speak "yes" or "no" clearly
4. The system will classify your response and save it

## Files Created

- `voice_responses.db` - SQLite database
- `recordings/` - Directory with recorded audio files

