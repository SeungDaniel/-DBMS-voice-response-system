# Automatic Voice Response System

A simple SQL-based automatic voice response system that records audio, classifies it as yes/no, removes noise, and stores results in SQLite.

## Features

- 🎤 Record short audio segments from microphone
- 🔊 Automatic noise reduction for cleaner audio
- 🤖 Automatic yes/no classification using speech recognition
- 💾 SQLite database storage for all responses
- 📊 Statistics and response history tracking

## Requirements

- Python 3.7+
- Working microphone
- Internet connection (for Google Speech Recognition)

## Installation

1. Clone or download this repository:
```bash
cd voice_response_system
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

Note: On macOS, you may need to install portaudio first:
```bash
brew install portaudio
```

On Linux:
```bash
sudo apt-get install portaudio19-dev  # Ubuntu/Debian
```

## Usage

### Basic Usage

Record and classify a voice response:
```bash
python main.py
```

This will:
1. Wait for you to press Enter
2. Record for 2 seconds
3. Reduce noise from the recording
4. Classify as yes/no
5. Save the audio file
6. Store the result in SQLite

### Advanced Options

Show statistics:
```bash
python main.py --stats
```

Show recent responses:
```bash
python main.py --recent 5
```

Custom recording duration (in seconds):
```bash
python main.py --duration 3
```

Skip noise reduction:
```bash
python main.py --no-noise-reduction
```

Don't save audio files:
```bash
python main.py --no-save-audio
```

## Database

The system creates a SQLite database file `voice_responses.db` with the following schema:

```sql
CREATE TABLE responses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    classification TEXT NOT NULL,
    confidence TEXT,
    audio_file TEXT,
    notes TEXT
)
```

### Viewing the Database

You can use any SQLite viewer or command line to inspect the database:

```bash
sqlite3 voice_responses.db
```

Then run queries like:
```sql
-- View all responses
SELECT * FROM responses;

-- Count by classification
SELECT classification, COUNT(*) as count 
FROM responses 
GROUP BY classification;

-- Recent responses
SELECT * FROM responses 
ORDER BY timestamp DESC 
LIMIT 10;
```

## Project Structure

```
voice_response_system/
├── main.py              # Main application entry point
├── audio_recorder.py    # Audio recording functionality
├── noise_reducer.py     # Noise reduction processing
├── classifier.py        # Yes/No classification
├── database.py          # SQLite database operations
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── voice_responses.db  # SQLite database (created on first run)
└── recordings/         # Audio files (created on first run)
```

## How It Works

1. **Recording**: Uses PyAudio to capture audio from the microphone at 16kHz
2. **Noise Reduction**: Applies spectral gating to reduce background noise
3. **Classification**: Uses Google Speech Recognition API to transcribe audio and detect yes/no keywords
4. **Storage**: Saves results with timestamp to SQLite database

## Troubleshooting

### No Microphone Found
Make sure your microphone is connected and permissions are granted to Python/terminal.

### Speech Recognition Fails
- Check your internet connection (Google Speech Recognition requires internet)
- Speak clearly into the microphone
- Try speaking "yes" or "no" more clearly

### PyAudio Installation Issues
On macOS:
```bash
brew install portaudio
pip install pyaudio
```

On Linux:
```bash
sudo apt-get install portaudio19-dev python3-pyaudio
```

## License

This project is provided as-is for educational purposes.

