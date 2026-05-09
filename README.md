# 🎤 AI Voice Transcription System

A modern web application for speaker-labeled audio transcription using AI and voice analysis.

## ✨ Features

- **🎙️ Live Recording**: Record audio directly from your microphone
- **📁 File Upload**: Upload pre-recorded audio files (WAV, MP3, M4A, FLAC)
- **🎯 Speaker Diarization**: Identify different speakers in conversations
- **🌍 English Detection**: Automatic language validation and correction
- **💾 Download Options**: Export transcripts as TXT or CSV
- **🎨 Multiple Themes**: Light, Dark, and Colorful themes
- **📱 Responsive Design**: Works on desktop and mobile devices

## 🚀 Quick Start

### Option 1: One-Command Start (Recommended)
```bash
python3 start_app.py
```

### Option 2: Manual Start
```bash
# Terminal 1: Start Backend
cd backend
python3 main.py

# Terminal 2: Start Frontend
cd frontend
python3 server.py
```

## 🌐 Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 🛠️ Technology Stack

### Frontend
- **HTML5**: Modern semantic markup
- **CSS3**: Responsive design with animations
- **JavaScript**: Interactive features and API integration
- **Font Awesome**: Beautiful icons

### Backend
- **FastAPI**: High-performance Python web framework
- **Hugging Face Whisper**: Speech-to-text transcription
- **Pyannote.audio**: Speaker diarization
- **Librosa**: Audio processing and analysis

## 📋 Requirements

- Python 3.8+
- Hugging Face API token
- Modern web browser with microphone access

## 🔧 Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment**:
   ```bash
   cp env.example .env
   # Edit .env and add your HF_TOKEN
   ```

3. **Start the Application**:
   ```bash
   python3 start_app.py
   ```

## 🎯 Usage

### Upload & Transcribe
1. Go to the "Upload & Transcribe" tab
2. Drag and drop an audio file or click to browse
3. Wait for processing (usually 10-30 seconds)
4. View your transcript and download as needed

### Live Recording
1. Go to the "Live Recording" tab
2. Click "Start Recording" and speak clearly
3. Click "Stop Recording" when finished
4. Click "Process Recording" to get your transcript

## 🎨 Themes

- **Light**: Clean and professional
- **Dark**: Easy on the eyes
- **Colorful**: Vibrant and modern

## 📁 Project Structure

```
├── backend/
│   ├── main.py              # FastAPI application
│   ├── audio_processor.py   # Audio processing logic
│   ├── config.py           # Configuration settings
│   └── transcript_merger.py # Transcript merging
├── frontend/
│   ├── index.html          # Main HTML file
│   ├── styles.css          # CSS styles
│   ├── script.js           # JavaScript functionality
│   └── server.py           # Frontend server
├── start_app.py            # Application startup script
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables
└── README.md              # This file
```

## 🔍 API Endpoints

- `GET /health` - Health check
- `POST /transcribe` - Upload audio file for transcription
- `POST /transcribe-live` - Process live recorded audio

## 🐛 Troubleshooting

### Backend Issues
- Check if port 8000 is available
- Verify your HF_TOKEN in .env file
- Check backend logs for errors

### Frontend Issues
- Check if port 3000 is available
- Ensure backend is running on port 8000
- Check browser console for JavaScript errors

### Microphone Issues
- Grant microphone permissions in your browser
- Use HTTPS for microphone access in production
- Check browser compatibility

## 🚀 Deployment

For production deployment:

1. **Use a production WSGI server** (e.g., Gunicorn)
2. **Configure HTTPS** for microphone access
3. **Set up proper CORS** for your domain
4. **Use environment variables** for configuration

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

If you encounter any issues, please check the troubleshooting section or create an issue in the repository.