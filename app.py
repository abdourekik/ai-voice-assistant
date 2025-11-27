from flask import Flask, render_template, request, jsonify, send_file
from groq import Groq
from dotenv import load_dotenv
import os
from gtts import gTTS
from datetime import datetime
import base64
import io

load_dotenv()

app = Flask(__name__)

# Initialize Groq
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Create directories
if not os.path.exists('static/audio'):
    os.makedirs('static/audio')

# Store conversation history
conversations = {}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/transcribe', methods=['POST'])
def transcribe():
    """Transcribe audio using Groq's Whisper"""
    try:
        if 'audio' not in request.files:
            return jsonify({"success": False, "error": "No audio file provided"})
        
        audio_file = request.files['audio']
        
        # Save temporarily
        temp_path = os.path.join('static/audio', f'temp_{datetime.now().strftime("%Y%m%d_%H%M%S")}.wav')
        audio_file.save(temp_path)
        
        # Transcribe using Groq Whisper
        with open(temp_path, 'rb') as file:
            transcription = client.audio.transcriptions.create(
                file=(temp_path, file.read()),
                model="whisper-large-v3",
                response_format="text"
            )
        
        # Clean up temp file
        try:
            os.remove(temp_path)
        except:
            pass
        
        return jsonify({
            "success": True,
            "text": transcription
        })
        
    except Exception as e:
        print(f"Transcription error: {str(e)}")
        return jsonify({
            "success": False,
            "error": str(e)
        })

@app.route('/chat', methods=['POST'])
def chat():
    """Get AI response"""
    try:
        data = request.json
        user_message = data.get('message')
        session_id = data.get('session_id', 'default')
        
        if not user_message:
            return jsonify({"success": False, "error": "No message provided"})
        
        # Initialize conversation history
        if session_id not in conversations:
            conversations[session_id] = []
        
        # Add user message
        conversations[session_id].append({
            "role": "user",
            "content": user_message
        })
        
        # Get AI response
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a helpful voice assistant. Keep responses concise and conversational, as they will be spoken aloud."}
            ] + conversations[session_id],
            temperature=0.7,
            max_tokens=150  # Keep responses short for voice
        )
        
        ai_message = response.choices[0].message.content
        
        # Add AI response to history
        conversations[session_id].append({
            "role": "assistant",
            "content": ai_message
        })
        
        return jsonify({
            "success": True,
            "response": ai_message
        })
        
    except Exception as e:
        print(f"Chat error: {str(e)}")
        return jsonify({
            "success": False,
            "error": str(e)
        })

@app.route('/synthesize', methods=['POST'])
def synthesize():
    """Convert text to speech"""
    try:
        data = request.json
        text = data.get('text')
        
        if not text:
            return jsonify({"success": False, "error": "No text provided"})
        
        # Generate speech
        tts = gTTS(text=text, lang='en', slow=False)
        
        # Save to memory
        audio_io = io.BytesIO()
        tts.write_to_fp(audio_io)
        audio_io.seek(0)
        
        # Convert to base64
        audio_base64 = base64.b64encode(audio_io.read()).decode('utf-8')
        
        return jsonify({
            "success": True,
            "audio": audio_base64
        })
        
    except Exception as e:
        print(f"TTS error: {str(e)}")
        return jsonify({
            "success": False,
            "error": str(e)
        })

@app.route('/clear_history', methods=['POST'])
def clear_history():
    """Clear conversation history"""
    data = request.json
    session_id = data.get('session_id', 'default')
    
    if session_id in conversations:
        conversations[session_id] = []
    
    return jsonify({"success": True})

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🎙️ AI Voice Assistant")
    print("="*60)
    print("\n🌐 Open your browser: http://localhost:5000")
    print("\n💡 Features:")
    print("   • Speech-to-Text (Groq Whisper)")
    print("   • AI Chat (Groq Llama)")
    print("   • Text-to-Speech (Google TTS)")
    print("   • Voice conversation mode")
    print("\n" + "="*60 + "\n")
    
    app.run(debug=True, port=5000)