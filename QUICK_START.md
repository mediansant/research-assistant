# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Up Environment
```bash
# Copy the example file
cp env_example.txt .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=your_actual_api_key_here
```

### 3. Test Your Setup
```bash
python test_setup.py
```

### 4. Start the Application
```bash
python start.py
```

### 5. Open Your Browser
Go to: http://localhost:8000

## 🎯 How to Use

1. **Enter a research topic** (e.g., "AI trends 2024")
2. **Select research depth** (basic/intermediate/advanced)
3. **Click "Start Research"**
4. **Wait for results** (usually 1-3 minutes)

## 🔧 What's Happening Behind the Scenes

### LangGraph Workflow
- **State Management**: Tracks research progress through stages
- **Error Handling**: Graceful failure recovery
- **Workflow Orchestration**: Coordinates the research process

### CrewAI Agents
- **Research Analyst**: Gathers initial information using search tools
- **Data Analyst**: Analyzes findings and identifies patterns
- **Research Synthesizer**: Creates comprehensive final reports

## 📝 Example Research Topics

Try these topics to test the system:

- "Blockchain technology in healthcare"
- "Climate change impact on agriculture"
- "Renewable energy adoption rates"
- "Machine learning in cybersecurity"

## 🛠️ Troubleshooting

### Common Issues

**"OpenAI API key not found"**
- Make sure you've created a `.env` file
- Ensure your API key is correct and has credits

**"Import errors"**
- Run: `pip install -r requirements.txt`
- Check Python version (3.8+ required)

**"Research tool errors"**
- Check your internet connection
- Some tools may have rate limits

### Getting Help

1. Run the test script: `python test_setup.py`
2. Check the full README.md for detailed documentation
3. Ensure all files are in the correct directory structure

## 🎉 You're Ready!

Your research assistant is now ready to help you explore any topic with the power of LangGraph and CrewAI working together!
