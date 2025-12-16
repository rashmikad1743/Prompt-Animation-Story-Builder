# Prompt-to-Animation Story Builder

A powerful application that converts text prompts into animated stories using AI and Manim animation engine.

## 🎯 Features

- **AI-Powered Story Generation**: Uses Groq API to generate creative stories from text prompts
- **Automated Animation**: Converts stories into visual animations using Manim
- **Interactive Interface**: Built with Streamlit for easy user interaction
- **Customizable Animations**: Multiple animation styles and options

## 📋 Prerequisites

- Python 3.8 or higher
- FFmpeg (required for Manim video rendering)
- Groq API key

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "Prompt-to-Animation Story Builder"
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up API keys**
   - Get your Groq API key from [Groq Console](https://console.groq.com)
   - Create a `.env` file or configure it in the application

## 📦 Dependencies

- **streamlit**: Web interface framework
- **groq**: AI model integration for story generation
- **manim**: Mathematical animation engine for creating videos

## 🎮 Usage

1. **Run the application**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser** to `http://localhost:8501`

3. **Generate animations**:
   - Enter your story prompt
   - Configure animation settings
   - Click generate to create your animated story

## 📁 Project Structure

```
Prompt-to-Animation Story Builder/
├── app.py                 # Main Streamlit application
├── animation_engine.py    # Manim animation logic
├── groq_engine.py        # Groq API integration
├── prompts.py            # Prompt templates
├── requirements.txt      # Python dependencies
└── README.md            # Project documentation
```

## 🛠️ Configuration

### Groq API Setup
Add your Groq API key in the application settings or as an environment variable:
```bash
export GROQ_API_KEY="your-api-key-here"
```

### FFmpeg Installation
- **Windows**: Download from [FFmpeg.org](https://ffmpeg.org/download.html) and add to PATH
- **macOS**: `brew install ffmpeg`
- **Linux**: `sudo apt-get install ffmpeg`

## 💡 Example Prompts

- "A robot learning to dance in a futuristic city"
- "A journey through the solar system"
- "Mathematical concepts coming to life"

## 🐛 Troubleshooting

### Common Issues

1. **Import errors**: Ensure all dependencies are installed
   ```bash
   pip install -r requirements.txt
   ```

2. **FFmpeg not found**: Install FFmpeg and add to system PATH

3. **API key errors**: Verify your Groq API key is correctly configured

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Groq for AI capabilities
- Manim Community for the animation engine
- Streamlit for the web framework

## 📞 Support

For issues and questions, please open an issue in the repository.
