# 📋 Meeting Action Tracker

A mini app that turns meeting transcripts (or audio) into a structured action tracker with owners and tasks.

## Features

- 📤 Upload meeting transcripts (.txt, .md)
- 🎤 Upload audio files (.mp3, .wav, .m4a, .mp4) - automatically transcribed using Whisper
- 🔍 Extract action items using AI with structured output
- 📊 Visualize results in table and list format
- 📥 Export as JSON or CSV
- 🔗 Shareable output

## Setup

1. **Clone the repository:**
```bash
git clone <your-repo-url>
cd prompt-engineering
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Set your OpenAI API key:**
```bash
export OPENAI_API_KEY="your-api-key-here"
```

Or on Windows PowerShell:
```powershell
$env:OPENAI_API_KEY="your-api-key-here"
```

Or create a `.env` file (requires `python-dotenv`):
```
OPENAI_API_KEY=your-api-key-here
```

4. **Create a `.env` file:**
```
OPENAI_API_KEY=your-api-key-here
```

5. **Run the app:**

For the simple agent chat interface:
```bash
streamlit run simple_app.py
```

For the full meeting action tracker:
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Usage

1. Upload a meeting transcript (.txt, .md) or audio file (.mp3, .wav, .m4a, .mp4)
   - Try the included `sample_transcript.txt` for testing!
2. If audio, wait for automatic transcription
3. Click "Extract Actions" to process the transcript
4. View the extracted action items in table and list format
5. Download as JSON or CSV to share with your team

## Output Format

The app extracts actions in the following JSON format:
```json
{
  "actions": [
    {
      "owner": "John Doe",
      "task": "Follow up with the client about the proposal"
    },
    {
      "owner": "Jane Smith",
      "task": "Prepare the quarterly report"
    }
  ]
}
```

## Demo

[Add your Loom link here after recording]

## Tech Stack

- **Streamlit** - Web app framework
- **OpenAI API** - For action extraction and audio transcription
- **Pandas** - For data manipulation and CSV export

## License

MIT

