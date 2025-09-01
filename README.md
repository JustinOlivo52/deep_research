# Deep Research Streamlit App

A powerful Streamlit application that leverages OpenAI's GPT-4 models to conduct comprehensive research on any topic. The app uses web search capabilities to gather information and generate detailed research reports.

## Features

- 🔍 **Interactive Research Process**: Step-by-step research workflow with clarifying questions
- 🌐 **Web Search Integration**: Automated web searches using OpenAI's web search tools
- 📊 **Comprehensive Reports**: Detailed research reports with inline citations and references
- 💾 **Export Options**: Download reports in TXT and JSON formats
- 🔄 **Iterative Research**: Automatically conducts additional searches if initial results are insufficient
- 🎨 **Modern UI**: Clean, intuitive Streamlit interface

## Prerequisites

- Python 3.8 or higher
- OpenAI API key with access to GPT-4 models
- Internet connection for web searches

## Installation

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd deep-research-streamlit
```

### 2. Create Virtual Environment

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up API Key

You have two options for providing your OpenAI API key:

**Option A: Environment File (Recommended for production)**
Create a `.env` file in the project root:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

**Option B: App Interface (Easiest for testing)**
Enter your API key directly in the app's sidebar when you run it.

**Note**: Replace `your_openai_api_key_here` with your actual OpenAI API key.

## Usage

### Running the Application

```bash
python -m streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`.

### How to Use

1. **Enter API Key**: In the sidebar, enter your OpenAI API key
2. **Input Research Topic**: Enter the topic you want to research
3. **Answer Questions**: Respond to 5 clarifying questions to refine your research
4. **Review Plan**: Check the research goal and planned search queries
5. **Start Research**: Click to begin the automated research process
6. **View Report**: Review the comprehensive research report
7. **Download Results**: Export the report in your preferred format

## Project Structure

```
deep-research-streamlit/
├── app.py                 # Main Streamlit application
├── config.py             # Configuration and constants
├── openai_client.py      # OpenAI API client wrapper
├── research_engine.py    # Research orchestration logic
├── requirements.txt      # Python dependencies
├── .gitignore           # Git ignore file
├── README.md            # This file
└── .env                 # Environment variables (create this)
```

## Configuration

### Models Used

- **Primary Model**: `gpt-4.1` for complex research tasks
- **Secondary Model**: `gpt-4.1-mini` for clarifying questions
- **Tools**: Web search capabilities enabled

### Customization

You can modify the following in `config.py`:

- Model names and configurations
- Developer message for AI instructions
- Streamlit page configuration

## API Requirements

- **OpenAI API Key**: Required for all AI interactions
- **Model Access**: Access to GPT-4.1 and GPT-4.1-mini models
- **Web Search**: Enabled tools for web search functionality

## Error Handling

The application includes comprehensive error handling for:

- Missing API keys
- Network connectivity issues
- API rate limits
- Invalid responses
- Research timeouts

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues and questions:

1. Check the error messages in the application
2. Verify your API key and model access
3. Ensure stable internet connection
4. Review the OpenAI API documentation

## Changelog

### Version 1.0.0
- Initial release
- Streamlit web interface
- OpenAI GPT-4 integration
- Web search capabilities
- Comprehensive reporting
- Export functionality
