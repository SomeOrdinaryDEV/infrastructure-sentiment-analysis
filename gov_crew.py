from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool, ScrapeWebsiteTool, FileReadTool
from tools.custom_tool import SerperNewsTool
from google import genai
from dotenv import load_dotenv
load_dotenv()
import os
from pydantic import BaseModel, Field
from typing import List, Dict, Optional

os.environ['GEMINI_API_KEY'] = os.getenv('GEMINI_API_KEY')

# Initialize tools
news_tool = SerperNewsTool(max_usage_count=5)
serper_tool = SerperDevTool(max_usage_count=5)
scrape_tool = ScrapeWebsiteTool()
file_tool = FileReadTool()

# LLM configuration
llm = LLM(
    model="ollama/qwen3:8b",
    base_url="http://localhost:11434",
    temperature=0.6,
    supports_function_calling=False,
)

# ============= PYDANTIC OUTPUT MODELS =============

class RegulatoryComplianceOutput(BaseModel):
    compliance_score: int = Field(..., ge=1, le=100, description="Overall regulatory compliance score (1-100)")
    company: str = Field(..., description="Infrastructure project name")
    detailed_reasoning: str = Field(..., description="3-4 paragraph detailed analysis of compliance status")
    compliance_red_flags: List[str] = Field(default_factory=list, description="List of compliance violations or concerns")
    compliance_strengths: List[str] = Field(default_factory=list, description="List of areas with strong compliance")
    environmental_compliance_rating: int = Field(default=-1, ge=-1, le=100, description="Environmental compliance score (-1 if no data)")
    safety_compliance_rating: int = Field(default=-1, ge=-1, le=100, description="Safety compliance score (-1 if no data)")
    accessibility_compliance_rating: int = Field(default=-1, ge=-1, le=100, description="Accessibility compliance score (-1 if no data)")
    permit_status_summary: str = Field(default="", description="Summary of permit status (Complete/Pending/Missing)")
    regulatory_risk_timeline: str = Field(default="", description="Near-term compliance deadlines or reviews")

class BudgetFiscalOutput(BaseModel):
    fiscal_score: int = Field(..., ge=1, le=100, description="Fiscal responsibility score (1-100)")
    company: str = Field(..., description="Infrastructure project name")
    detailed_analysis: str = Field(..., description="3-4 paragraph fiscal analysis")
    fiscal_red_flags: List[str] = Field(default_factory=list, description="Budget overruns, funding gaps, transparency issues")
    fiscal_strengths: List[str] = Field(default_factory=list, description="Cost control, funding diversity, transparency")
    budget_variance_percentage: float = Field(default=0.0, description="Percentage over/under original budget")
    cost_efficiency_rating: int = Field(default=-1, ge=-1, le=100, description="Cost per unit vs benchmarks (-1 if no data)")
    funding_sustainability_rating: int = Field(default=-1, ge=-1, le=100, description="Long-term funding viability (-1 if no data)")
    financial_transparency_score: int = Field(default=-1, ge=-1, le=100, description="Quality of financial reporting (-1 if no data)")
    comparative_analysis: str = Field(default="", description="Comparison to 2-3 similar projects")

class PublicServiceOutput(BaseModel):
    public_service_score: int = Field(..., ge=1, le=100, description="Public service delivery score (1-100)")
    company: str = Field(..., description="Infrastructure project name")
    detailed_evaluation: str = Field(..., description="3-4 paragraph evaluation of public service delivery")
    public_service_red_flags: List[str] = Field(default_factory=list, description="Underutilization, accessibility gaps, unmet promises")
    public_service_strengths: List[str] = Field(default_factory=list, description="Exceeded expectations, strong accessibility, benefits")
    usage_achievement_rate: float = Field(default=0.0, description="Percentage of projected usage actually realized")
    accessibility_score: int = Field(default=-1, ge=-1, le=100, description="Coverage and access for all populations (-1 if no data)")
    employment_impact_score: int = Field(default=-1, ge=-1, le=100, description="Job creation vs promises (-1 if no data)")
    service_quality_rating: int = Field(default=-1, ge=-1, le=100, description="Reliability, safety, satisfaction (-1 if no data)")
    equity_assessment: str = Field(default="", description="Benefit distribution across communities")

class PoliticalGovernanceOutput(BaseModel):
    political_governance_score: int = Field(..., ge=1, le=100, description="Political governance score (1-100)")
    company: str = Field(..., description="Infrastructure project name")
    detailed_analysis: str = Field(..., description="3-4 paragraph political and governance analysis")
    political_governance_red_flags: List[str] = Field(default_factory=list, description="Opposition, conflicts, transparency concerns")
    political_governance_strengths: List[str] = Field(default_factory=list, description="Bipartisan support, collaboration, transparency")
    legislative_support_score: int = Field(default=-1, ge=-1, le=100, description="Voting patterns and authorizations (-1 if no data)")
    interagency_coordination_rating: int = Field(default=-1, ge=-1, le=100, description="Quality of governmental collaboration (-1 if no data)")
    governance_transparency_score: int = Field(default=-1, ge=-1, le=100, description="Openness and accountability (-1 if no data)")
    political_stability_assessment: str = Field(default="Unknown", description="Low/Medium/High risk of political changes")
    key_political_stakeholders: str = Field(default="", description="Primary government supporters and critics")

# ============= CREW DEFINITION =============

@CrewBase
class GovernmentPerspectiveCrew:
    """Government Officials Perspective Crew for Infrastructure Sentiment Analysis"""
    
    agents_config = 'config/gov_agents.yaml'
    tasks_config = 'config/gov_tasks.yaml'
    
    # ============= AGENTS =============
    
    @agent
    def regulatory_compliance_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['regulatory_compliance_analyst'],
            llm=llm,
            tools=[
                news_tool,        # For searching regulatory news and updates
                serper_tool,      # For searching regulatory databases     # For accessing EPA, OSHA, municipal records
                file_tool,        # For analyzing permit documents
            ],
            verbose=True,
            memory=True,
            max_iter=5,
        )
    
    @agent
    def budget_fiscal_auditor(self) -> Agent:
        return Agent(
            config=self.agents_config['budget_fiscal_auditor'],
            llm=llm,
            tools=[
                news_tool,        # For searching news on budget issues
                serper_tool,      # For searching budget documents, audit reports
                scrape_tool,      # For accessing municipal finance portals
                file_tool,        # For analyzing budget PDFs
            ],
            verbose=True,
            memory=True,
            max_iter=5,
        )
    
    @agent
    def public_service_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['public_service_analyst'],
            llm=llm,
            tools=[
                news_tool,        # For searching public service news and feedback
                serper_tool,      # For searching usage statistics, demographic data
                scrape_tool,      # For accessing census data, traffic/ridership reports
                file_tool,        # For analyzing service delivery reports
            ],
            verbose=True,
            memory=True,
            max_iter=5,
        )
    
    @agent
    def political_governance_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['political_governance_analyst'],
            llm=llm,
            tools=[
                news_tool,        # For searching political news and statements
                serper_tool,      # For searching political records, government proceedings
                scrape_tool,      # For accessing council minutes, legislative records
                news_tool,        # For political news and statements
            ],
            verbose=True,
            memory=True,
            max_iter=5,
        )
    
    # ============= TASKS =============
    
    @task
    def regulatory_compliance_assessment(self) -> Task:
        return Task(
            config=self.tasks_config['regulatory_compliance_assessment'],
            agent=self.regulatory_compliance_analyst(),
            output_json=RegulatoryComplianceOutput,
        )
    
    @task
    def budget_fiscal_analysis(self) -> Task:
        return Task(
            config=self.tasks_config['budget_fiscal_analysis'],
            agent=self.budget_fiscal_auditor(),
            output_json=BudgetFiscalOutput,
        )
    
    @task
    def public_service_assessment(self) -> Task:
        return Task(
            config=self.tasks_config['public_service_assessment'],
            agent=self.public_service_analyst(),
            output_json=PublicServiceOutput,
        )
    
    @task
    def political_governance_assessment(self) -> Task:
        return Task(
            config=self.tasks_config['political_governance_assessment'],
            agent=self.political_governance_analyst(),
            output_json=PoliticalGovernanceOutput,
        )
    
    @task
    def government_synthesis_report(self) -> Task:
        
        return Task(
            config=self.tasks_config['government_synthesis_report'],
            agent=self.political_governance_analyst(),  # Use as synthesis coordinator

            context=[
                self.regulatory_compliance_assessment(),
                self.budget_fiscal_analysis(),
                self.public_service_assessment(),
                self.political_governance_assessment(),
            ]
        )
    
    # ============= CREW =============
    
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            memory=False,
            output_log_file='output/government_crew_log.txt'
        )