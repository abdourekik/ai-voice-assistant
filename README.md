# 🎙️ AI Voice Assistant - Intelligent Speech-Powered Chat

A sophisticated voice-enabled AI assistant featuring real-time speech-to-text, conversational AI, and text-to-speech capabilities. Built with a beautiful Spotify-inspired interface for natural, hands-free interaction.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)
![Groq](https://img.shields.io/badge/Groq-Whisper-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🌟 Overview

AI Voice Assistant transforms how users interact with AI by enabling natural voice conversations. Speak naturally, get intelligent responses, and optionally hear them spoken back - all through an elegant, user-friendly interface.

## ✨ Key Features

### 🎤 Advanced Speech Recognition
- **Real-time transcription** using Groq Whisper (large-v3 model)
- Hold-to-speak recording interface
- Instant audio processing
- High accuracy transcription (95%+)
- Background noise handling

### 🤖 Intelligent Conversation
- Powered by Llama 3.1 8B Instant
- **Context-aware responses** - remembers conversation history
- Natural, conversational tone
- Concise responses optimized for voice
- Multi-turn dialogue support

### 🔊 Text-to-Speech Synthesis
- Google Text-to-Speech integration
- Natural-sounding voice output
- **Adjustable speaking speed** (slow, normal, fast)
- Base64 audio streaming
- Smooth playback experience

### 🎨 Beautiful User Interface
- **Spotify-inspired design** - dark theme, modern aesthetics
- Responsive layout (desktop + mobile)
- Real-time status indicators
- Smooth animations
- Intuitive controls

### 💬 Advanced Features
- Toggle voice responses on/off
- Type messages as alternative input
- Clear conversation history
- Session management
- Visual recording feedback
- Error handling with user-friendly messages

## 🛠️ Tech Stack

**Backend:**
- Python 3.10+
- Flask (Web Framework)
- Groq API (Whisper + Llama 3.1)
- gTTS (Google Text-to-Speech)

**Frontend:**
- HTML5/CSS3
- Vanilla JavaScript
- Web Audio API
- MediaRecorder API

**AI/ML:**
- Groq Whisper Large V3 (Speech-to-Text)
- Groq Llama 3.1 8B Instant (Conversational AI)
- Google TTS (Text-to-Speech)

## 📦 Installation

### Prerequisites
- Python 3.10 or higher
- Groq API key ([Get one free](https://console.groq.com))
- Modern web browser with microphone access
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ai-voice-assistant.git
cd ai-voice-assistant
```

2. **Create virtual environment**
```bash
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

**requirements.txt:**
```
flask
groq
python-dotenv
gtts
```

4. **Configure environment variables**

Create `.env` file:
```env
GROQ_API_KEY=your_groq_api_key_here
```

5. **Run the application**
```bash
python app.py
```

6. **Open in browser**
```
http://localhost:5000
```

7. **Grant microphone permission** when prompted

## 🚀 Usage

### Basic Voice Interaction

1. **Start Speaking**
   - Hold down the "HOLD TO SPEAK" button
   - Speak clearly into your microphone
   - Release button when finished

2. **AI Processing**
   - Audio is transcribed to text
   - AI generates intelligent response
   - Response appears in chat

3. **Voice Responses** (Optional)
   - Toggle "Voice Responses" switch
   - AI speaks responses aloud
   - Adjust speaking speed in settings

### Text Input Alternative

- Type message in text box at bottom
- Press Enter or click send button
- Same AI intelligence, no voice needed

### Managing Conversations

- **Clear History:** Remove all messages
- **View Status:** Check current operation
- **Adjust Speed:** Change TTS playback rate

## 📁 Project Structure
```
ai-voice-assistant/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables
├── .gitignore             # Git ignore rules
├── README.md              # This file
│
├── templates/
│   └── index.html         # Web interface
│
├── static/
│   ├── style.css          # Spotify-inspired styling
│   └── audio/             # Temporary audio storage
│       └── *.wav
│
└── screenshots/           # Project screenshots
    ├── main.png
    ├── recording.png
    └── conversation.png
```

## 🎨 Screenshots

### Main Interface
![Main Interface](screenshots/main.png)
*Clean Spotify-inspired voice assistant interface*

### Voice Recording
![Recording](screenshots/recording.png)
*Visual feedback during voice recording*

### Conversation Flow
![Conversation](screenshots/conversation.png)
*Natural conversation with context memory*

## 🔧 API Endpoints

### POST `/transcribe`
Transcribe audio to text using Groq Whisper

**Request:**
```javascript
FormData with audio file
```

**Response:**
```json
{
  "success": true,
  "text": "Transcribed speech text"
}
```

### POST `/chat`
Get AI response to user message

**Request:**
```json
{
  "message": "User's question",
  "session_id": "unique_session_id"
}
```

**Response:**
```json
{
  "success": true,
  "response": "AI's response"
}
```

### POST `/synthesize`
Convert text to speech audio

**Request:**
```json
{
  "text": "Text to speak"
}
```

**Response:**
```json
{
  "success": true,
  "audio": "base64_encoded_audio"
}
```

### POST `/clear_history`
Clear conversation history

**Request:**
```json
{
  "session_id": "session_id"
}
```

**Response:**
```json
{
  "success": true
}
```

## ⚙️ Configuration

### Adjust AI Parameters

In `app.py`:
```python
# Speech-to-Text Model
model="whisper-large-v3"

# Conversational AI
model="llama-3.1-8b-instant"
temperature=0.7          # Response creativity
max_tokens=150           # Keep responses concise for voice
```

### Customize Voice Settings

In `index.html`:
```javascript
// TTS Speed Options
speedSelect.value = "1.0"  // 0.8 (slow), 1.0 (normal), 1.2 (fast)
```

## 🎯 Use Cases

### Personal Use
- Hands-free note-taking
- Voice journaling
- Quick questions while multitasking
- Language practice conversations

### Professional Use
- Voice-controlled workflows
- Meeting note assistant
- Accessibility tool for typing difficulties
- Customer service prototype

### Educational Use
- Language learning practice
- Interview practice
- Speech therapy tool
- Voice command training

### Accessibility
- Assistive technology for visually impaired
- Alternative input for motor disabilities
- Dyslexia-friendly interface
- Elderly-friendly technology

## 📊 Performance Metrics

- **Transcription Speed:** ~1-2 seconds
- **AI Response Time:** ~2-3 seconds
- **TTS Generation:** ~1-2 seconds
- **Total Interaction:** ~4-7 seconds
- **Accuracy:** 95%+ for clear speech
- **Supported Audio:** WAV format
- **Max Recording:** No hard limit

## 🔮 Roadmap

### Version 2.0
- [ ] Wake word detection ("Hey Assistant")
- [ ] Multi-language support (Spanish, French, Arabic)
- [ ] Voice commands for app actions
- [ ] Offline mode with local models
- [ ] Voice activity detection (VAD)
- [ ] Background noise suppression

### Version 2.1
- [ ] Smart home integration
- [ ] Calendar/reminder commands
- [ ] Email dictation
- [ ] Custom voice cloning
- [ ] Emotion detection in speech
- [ ] iOS/Android mobile apps

### Version 3.0
- [ ] Multi-speaker recognition
- [ ] Real-time translation
- [ ] Meeting transcription
- [ ] Voice biometrics
- [ ] Custom command creation
- [ ] API for developers

## 🐛 Troubleshooting

### Microphone Not Working
- Check browser permissions (chrome://settings/content/microphone)
- Ensure microphone is not muted
- Try different browser (Chrome/Edge recommended)
- Check system audio settings

### Slow Transcription
- Check internet connection
- Groq API may be under load
- Try shorter audio clips
- Consider local Whisper model for production

### Audio Not Playing
- Check browser audio permissions
- Verify speakers/headphones connected
- Check volume levels
- Try different browser

### API Errors
- Verify GROQ_API_KEY in .env file
- Check API quota/limits
- Ensure valid API key
- Check Groq service status

## 🤝 Contributing

Contributions welcome! Here's how:

1. Fork the repository
2. Create feature branch (`git checkout -b feature/VoiceCommand`)
3. Commit changes (`git commit -m 'Add voice commands'`)
4. Push to branch (`git push origin feature/VoiceCommand`)
5. Open Pull Request

### Development Guidelines
- Follow PEP 8 for Python code
- Use ESLint for JavaScript
- Add comments for complex logic
- Update README for new features
- Test on multiple browsers

## 📝 License

MIT License - see [LICENSE](LICENSE) file

## 👤 Author

**Abderrahmen Rekik**
- GitHub: [@abdourekik](https://github.com/abdourekik)
- LinkedIn: [Your Profile](https://linkedin.com/in/yourprofile)
- Email: rekikabderrahmen52@gmail.com

## 🙏 Acknowledgments

- [Groq](https://groq.com) - Lightning-fast AI inference
- [Google TTS](https://cloud.google.com/text-to-speech) - Natural voice synthesis
- [Flask](https://flask.palletsprojects.com/) - Web framework
- Spotify - Design inspiration
- Open source community

## 📚 Resources

- [Groq Whisper Docs](https://console.groq.com/docs/speech-text)
- [Web Audio API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API)
- [MediaRecorder API](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder)
- [Voice UI Best Practices](https://www.nngroup.com/articles/voice-interaction/)

## 🔒 Privacy & Security

- Audio processed in real-time, not stored permanently
- Conversations stored in memory only (cleared on restart)
- API keys secured in environment variables
- No user data collection
- HTTPS recommended for production

## 💬 Support

Questions? Issues?
- Open an [Issue](https://github.com/abdourekik/ai-voice-assistant/issues)
- Start a [Discussion](https://github.com/abdourekik/ai-voice-assistant/discussions)
- Email: rekikabderrahmen52@gmail.com

---

⭐ **Star this repo if you found it helpful!**

**Built with ❤️ for hands-free AI interaction**

*Speak naturally. Get intelligent responses. That's it.*
