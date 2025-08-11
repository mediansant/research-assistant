# Research Assistant - LangGraph + CrewAI

A powerful research assistant that combines **LangGraph** for workflow orchestration and **CrewAI** for multi-agent research capabilities. This application demonstrates how to integrate these two powerful frameworks to create intelligent, automated research workflows.

## 🚀 Features

- **Multi-Agent Research**: Uses CrewAI agents for specialized research tasks
- **Workflow Orchestration**: LangGraph manages the research workflow state and flow
- **Web Interface**: Beautiful, responsive web UI for easy interaction
- **Research Depth Control**: Choose from basic, intermediate, or advanced research depth
- **Real-time Status Updates**: Track research progress in real-time
- **Error Handling**: Robust error handling and recovery mechanisms

## 🏗️ Architecture

### LangGraph Workflow
The application uses LangGraph to orchestrate a three-stage research workflow:

1. **Initial Research**: Gather basic information and facts
2. **Detailed Analysis**: Analyze findings and identify patterns
3. **Synthesis**: Create comprehensive final report

### CrewAI Agents
Three specialized agents work together:

- **Research Analyst**: Conducts initial research using search tools
- **Data Analyst**: Analyzes findings and provides insights
- **Research Synthesizer**: Creates final comprehensive reports

## 📋 Prerequisites

- Python 3.8+
- OpenAI API key
- Internet connection for research tools

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd research-assistant
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   ```bash
   cp env_example.txt .env
   # Edit .env and add your OpenAI API key
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Open your browser** and go to `http://localhost:8000`

## 🔧 Configuration

### Environment Variables

Create a `.env` file with the following variables:

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-3.5-turbo  # Optional: default model
OPENAI_TEMPERATURE=0.7      # Optional: default temperature
```

### Customizing Research Depth

The application supports three research depth levels:

- **Basic**: Quick overview and key facts
- **Intermediate**: Detailed analysis with patterns and trends
- **Advanced**: Comprehensive research with deep insights

## 🎯 Usage

1. **Enter a Research Topic**: Type your research topic in the input field
2. **Select Research Depth**: Choose the level of detail you need
3. **Start Research**: Click "Start Research" to begin the process
4. **View Results**: Watch as the system conducts research and displays results

### Example Research Topics

- "Artificial Intelligence trends 2024"
- "Climate change impact on agriculture"
- "Blockchain technology in healthcare"
- "Renewable energy adoption rates"

## 📁 Project Structure

```
research-assistant/
├── app.py                 # Main FastAPI application
├── research_assistant.py  # Core research logic (LangGraph + CrewAI)
├── requirements.txt       # Python dependencies
├── env_example.txt       # Environment variables template
├── README.md             # This file
├── templates/
│   └── index.html        # Web interface template
└── static/
    ├── css/
    │   └── style.css     # Custom styles
    └── js/
        └── app.js        # Frontend JavaScript
```

## 🔍 How It Works

### 1. Workflow Initialization
- User submits a research topic and depth preference
- LangGraph initializes the research state
- CrewAI agents are prepared with appropriate tools

### 2. Research Execution
- **Stage 1**: Research Analyst agent gathers initial information
- **Stage 2**: Data Analyst agent analyzes findings and patterns
- **Stage 3**: Research Synthesizer agent creates final report

### 3. State Management
- LangGraph maintains workflow state throughout the process
- Each stage updates the state with its findings
- Error handling ensures graceful failure recovery

### 4. Result Delivery
- Final synthesis is formatted and displayed
- User can view the complete research report
- Results can be cleared for new research

## 🛠️ Development

### Adding New Research Tools

To add new research capabilities:

1. **Add new tools** in `research_assistant.py`:
   ```python
   from langchain_community.tools import YourNewTool
   
   self.new_tool = YourNewTool()
   ```

2. **Update agents** to use the new tools:
   ```python
   tools=[self.search_tool, self.wikipedia_tool, self.new_tool]
   ```

### Extending the Workflow

To add new workflow stages:

1. **Add new node** in `_create_workflow()`:
   ```python
   workflow.add_node("new_stage", self._conduct_new_stage)
   ```

2. **Update edges** to include the new stage:
   ```python
   workflow.add_edge("detailed_analysis", "new_stage")
   workflow.add_edge("new_stage", "synthesis")
   ```

3. **Implement the stage method**:
   ```python
   async def _conduct_new_stage(self, state: ResearchState) -> ResearchState:
       # Your new stage logic here
       return state
   ```

## 🐛 Troubleshooting

### Common Issues

1. **OpenAI API Key Error**:
   - Ensure your API key is correctly set in `.env`
   - Check that you have sufficient API credits

2. **Import Errors**:
   - Make sure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version compatibility

3. **Research Tool Errors**:
   - Ensure internet connection is available
   - Some tools may have rate limits

### Debug Mode

Enable debug mode by setting `DEBUG=True` in your `.env` file for detailed logging.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [LangGraph](https://github.com/langchain-ai/langgraph) - Workflow orchestration
- [CrewAI](https://github.com/joaomdmoura/crewAI) - Multi-agent framework
- [LangChain](https://github.com/langchain-ai/langchain) - LLM framework
- [FastAPI](https://fastapi.tiangolo.com/) - Web framework

## 📞 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section
2. Review the documentation
3. Open an issue on GitHub

---

**Happy Researching! 🚀**
