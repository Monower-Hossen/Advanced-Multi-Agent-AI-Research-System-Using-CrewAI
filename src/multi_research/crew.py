
from pathlib import Path

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task


@CrewBase
class MultiResearchCrew:
    """Multi-Agent Research AI Crew."""

    config_dir = Path(__file__).parent / "config"

    agents_config = str(config_dir / "agent.yaml")
    tasks_config = str(config_dir / "tasks.yaml")

    @agent
    def senior_research_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["senior_research_analyst"],
            verbose=True,
        )

    @agent
    def research_fact_checker(self) -> Agent:
        return Agent(
            config=self.agents_config["research_fact_checker"],
            verbose=True,
        )

    @agent
    def technical_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["technical_analyst"],
            verbose=True,
        )

    @agent
    def professional_report_writer(self) -> Agent:
        return Agent(
            config=self.agents_config["professional_report_writer"],
            verbose=True,
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config["research_task"],
        )

    @task
    def fact_checking_task(self) -> Task:
        return Task(
            config=self.tasks_config["fact_checking_task"],
        )

    @task
    def technical_analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config["technical_analysis_task"],
        )

    @task
    def report_writing_task(self) -> Task:
        return Task(
            config=self.tasks_config["report_writing_task"],
            output_file="output/research_report.md",
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
