import asyncio
import os
from typing import Dict, Any, List, Optional
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from pydantic import BaseModel, Field
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.tools import WikipediaQueryRun

class ResearchState(BaseModel):
    """State for the research workflow"""
    topic: str = Field(description="The research topic")
    depth: str = Field(description="Research depth: basic, intermediate, advanced")
    initial_research: str = Field(default="", description="Initial research findings")
    detailed_analysis: str = Field(default="", description="Detailed analysis")
    synthesis: str = Field(default="", description="Final synthesis and recommendations")
    current_step: str = Field(default="start", description="Current step in the workflow")
    error: str = Field(default="", description="Any error messages")

class ResearchAssistant:
    """Research Assistant combining LangGraph and CrewAI"""
    
    def __init__(self):
        # Initialize LLM
        self.llm = ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=0.7,
            api_key=os.getenv("OPENAI_API_KEY")
        )
        
        # Initialize tools
        self.search_tool = DuckDuckGoSearchRun()
        self.wikipedia_tool = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())
        
        # Initialize CrewAI agents
        self.researcher_agent = Agent(
            role="Research Analyst",
            goal="Conduct thorough initial research on the given topic",
            backstory="""You are an expert research analyst with years of experience in 
            gathering and analyzing information from various sources. You excel at finding 
            relevant, accurate, and up-to-date information.""",
            verbose=True,
            allow_delegation=False,
            tools=[self.search_tool, self.wikipedia_tool],
            llm=self.llm
        )
        
        self.analyst_agent = Agent(
            role="Data Analyst",
            goal="Analyze research findings and provide detailed insights",
            backstory="""You are a skilled data analyst who excels at interpreting 
            research findings, identifying patterns, and providing actionable insights. 
            You have a strong background in critical thinking and analysis.""",
            verbose=True,
            allow_delegation=False,
            tools=[self.search_tool],
            llm=self.llm
        )
        
        self.synthesizer_agent = Agent(
            role="Research Synthesizer",
            goal="Synthesize all findings into a comprehensive research report",
            backstory="""You are an expert research synthesizer who excels at combining 
            multiple sources of information into coherent, well-structured reports. 
            You have a talent for identifying key themes and creating actionable recommendations.""",
            verbose=True,
            allow_delegation=False,
            tools=[],
            llm=self.llm
        )
        
        # Create LangGraph workflow
        self.workflow = self._create_workflow()
    
    def _create_workflow(self) -> StateGraph:
        """Create the LangGraph workflow"""
        workflow = StateGraph(ResearchState)
        
        # Add nodes
        workflow.add_node("initial_research", self._conduct_initial_research)
        workflow.add_node("detailed_analysis", self._conduct_detailed_analysis)
        workflow.add_node("synthesis", self._create_synthesis)
        workflow.add_node("error_handler", self._handle_error)
        
        # Define edges
        workflow.add_edge("initial_research", "detailed_analysis")
        workflow.add_edge("detailed_analysis", "synthesis")
        workflow.add_edge("synthesis", END)
        workflow.add_edge("error_handler", END)
        
        # Set entry point
        workflow.set_entry_point("initial_research")
        
        # Add conditional edges
        workflow.add_conditional_edges(
            "initial_research",
            self._should_continue,
            {
                "continue": "detailed_analysis",
                "error": "error_handler"
            }
        )
        
        workflow.add_conditional_edges(
            "detailed_analysis",
            self._should_continue,
            {
                "continue": "synthesis",
                "error": "error_handler"
            }
        )
        
        return workflow.compile(checkpointer=MemorySaver())
    
    async def _conduct_initial_research(self, state: ResearchState) -> ResearchState:
        """Conduct initial research using CrewAI"""
        try:
            # Create research task
            research_task = Task(
                description=f"""Conduct initial research on the topic: {state.topic}
                
                Research depth: {state.depth}
                
                Please provide:
                1. Key facts and information about the topic
                2. Current trends and developments
                3. Important stakeholders or key players
                4. Recent news or events related to the topic
                
                Focus on finding accurate, up-to-date information from reliable sources.""",
                agent=self.researcher_agent,
                expected_output="A comprehensive initial research report with key findings"
            )
            
            # Create crew and execute
            crew = Crew(
                agents=[self.researcher_agent],
                tasks=[research_task],
                process=Process.sequential,
                verbose=True
            )
            
            result = crew.kickoff()
            
            state.initial_research = result
            state.current_step = "initial_research_completed"
            
        except Exception as e:
            state.error = f"Error in initial research: {str(e)}"
            state.current_step = "error"
        
        return state
    
    async def _conduct_detailed_analysis(self, state: ResearchState) -> ResearchState:
        """Conduct detailed analysis using CrewAI"""
        try:
            # Create analysis task
            analysis_task = Task(
                description=f"""Based on the initial research findings, conduct a detailed analysis of: {state.topic}
                
                Initial research findings: {state.initial_research}
                
                Please provide:
                1. Critical analysis of the findings
                2. Identification of patterns and trends
                3. Potential implications and impacts
                4. Areas that need further investigation
                5. Key insights and observations
                
                Research depth: {state.depth}""",
                agent=self.analyst_agent,
                expected_output="A detailed analysis report with insights and implications"
            )
            
            # Create crew and execute
            crew = Crew(
                agents=[self.analyst_agent],
                tasks=[analysis_task],
                process=Process.sequential,
                verbose=True
            )
            
            result = crew.kickoff()
            
            state.detailed_analysis = result
            state.current_step = "detailed_analysis_completed"
            
        except Exception as e:
            state.error = f"Error in detailed analysis: {str(e)}"
            state.current_step = "error"
        
        return state
    
    async def _create_synthesis(self, state: ResearchState) -> ResearchState:
        """Create final synthesis using CrewAI"""
        try:
            # Create synthesis task
            synthesis_task = Task(
                description=f"""Create a comprehensive synthesis and final report for: {state.topic}
                
                Initial research: {state.initial_research}
                Detailed analysis: {state.detailed_analysis}
                
                Please provide:
                1. Executive summary
                2. Key findings and insights
                3. Recommendations and next steps
                4. Conclusion
                5. Sources and references
                
                Format the report in a clear, professional manner suitable for stakeholders.""",
                agent=self.synthesizer_agent,
                expected_output="A comprehensive research report with synthesis and recommendations"
            )
            
            # Create crew and execute
            crew = Crew(
                agents=[self.synthesizer_agent],
                tasks=[synthesis_task],
                process=Process.sequential,
                verbose=True
            )
            
            result = crew.kickoff()
            
            state.synthesis = result
            state.current_step = "synthesis_completed"
            
        except Exception as e:
            state.error = f"Error in synthesis: {str(e)}"
            state.current_step = "error"
        
        return state
    
    async def _handle_error(self, state: ResearchState) -> ResearchState:
        """Handle errors in the workflow"""
        state.current_step = "error_handled"
        return state
    
    def _should_continue(self, state: ResearchState) -> str:
        """Determine if workflow should continue or handle error"""
        if state.error:
            return "error"
        return "continue"
    
    async def research_topic(self, topic: str, depth: str = "basic") -> str:
        """Main method to conduct research on a topic"""
        # Initialize state
        initial_state = ResearchState(
            topic=topic,
            depth=depth,
            current_step="start"
        )
        
        # Run the workflow
        config = {"configurable": {"thread_id": f"research_{topic.replace(' ', '_')}"}}
        result = await self.workflow.ainvoke(initial_state, config)
        
        # Return the final result
        if result.synthesis:
            return result.synthesis
        elif result.detailed_analysis:
            return result.detailed_analysis
        elif result.initial_research:
            return result.initial_research
        else:
            return f"Research completed but no results generated. Error: {result.error}"
