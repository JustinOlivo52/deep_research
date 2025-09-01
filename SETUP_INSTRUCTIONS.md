# Quick Setup Guide

## 🚀 Immediate Setup

### 1. Install Dependencies (Already Done!)
```bash
pip install streamlit openai==1.101.0 python-dotenv==1.0.0
```

### 2. API Key Setup
You have two options for providing your OpenAI API key:

**Option A: Environment File (Recommended for production)**
Create a `.env` file in the project root:
```env
OPENAI_API_KEY=your_actual_openai_api_key_here
```

**Option B: App Interface (Easiest for testing)**
Enter your API key directly in the app's sidebar when you run it.

### 3. Run the App
```bash
python -m streamlit run app.py
```

## 📁 Project Structure

```
Deep Research/
├── app.py                 # Main Streamlit application
├── config.py             # Configuration and constants
├── openai_client.py      # OpenAI API client wrapper
├── research_engine.py    # Research orchestration logic
├── requirements.txt      # Python dependencies
├── .gitignore           # Git ignore file
├── README.md            # Comprehensive documentation
├── setup.py             # Automated setup script
├── setup.bat            # Windows setup script
├── setup.sh             # Unix/Linux/macOS setup script
├── test_app.py          # Test script
└── SETUP_INSTRUCTIONS.md # This file
```

## 🔧 Configuration

The app uses the same parameters as your original `deep_research.py`:
- **Primary Model**: `gpt-4.1`
- **Secondary Model**: `gpt-4.1-mini`
- **Tools**: Web search capabilities enabled
- **Developer Message**: Expert Deep Researcher prompt

## 🎯 Features

- ✅ **Modular Design**: Clean separation of concerns
- ✅ **Interactive UI**: Step-by-step research workflow
- ✅ **Error Handling**: Comprehensive error management
- ✅ **Export Options**: Download reports in TXT and JSON
- ✅ **Progress Tracking**: Visual progress indicators
- ✅ **Session Management**: Maintains state across interactions

## 🚨 Important Notes

1. **API Key**: You must have a valid OpenAI API key with access to GPT-4.1 models
2. **Web Search**: Requires internet connection for research functionality
3. **Environment**: The app uses environment variables for security

## 🧪 Testing

Run the test script to verify everything works:
```bash
python test_app.py
```

## 📖 Usage

1. Enter your OpenAI API key in the sidebar
2. Input your research topic
3. Answer 5 clarifying questions
4. Review the research plan
5. Start the automated research process
6. View and download the comprehensive report

## 🆘 Troubleshooting

- **Import Errors**: Ensure all dependencies are installed
- **API Errors**: Verify your OpenAI API key and model access
- **Web Search Issues**: Check internet connectivity
- **Streamlit Issues**: Try `streamlit cache clear` if needed

## 🎉 Ready to Research!

Your Streamlit app is now ready to conduct deep research on any topic!
