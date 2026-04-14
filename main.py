from crewai import Agent, Task, Crew
import json

# ✅ Correct way to use Ollama in CrewAI
llm = "ollama/phi"

# ---------------------------
# AGENTS
# ---------------------------

damage_agent = Agent(
    role="Damage Assessment Agent",
    goal="Analyze disaster severity and affected areas",
    backstory="Expert in disaster analysis",
    llm=llm
)

resource_agent = Agent(
    role="Resource Allocation Agent",
    goal="Decide resources needed",
    backstory="Expert in disaster resource planning",
    llm=llm
)

rescue_agent = Agent(
    role="Rescue Planning Agent",
    goal="Create rescue plan",
    backstory="Expert in rescue operations",
    llm=llm
)

# ---------------------------
# TASKS
# ---------------------------

task1 = Task(
    description="Flood in Chennai affecting 200 people. Identify severity and areas.",
    expected_output="Severity and affected areas",
    agent=damage_agent
)

task2 = Task(
    description="Based on assessment, allocate resources",
    expected_output="Food, water, medical, rescue equipment",
    agent=resource_agent
)

task3 = Task(
    description="Create rescue and evacuation plan",
    expected_output="Step-by-step rescue plan",
    agent=rescue_agent
)

# ---------------------------
# CREW
# ---------------------------

crew = Crew(
    agents=[damage_agent, resource_agent, rescue_agent],
    tasks=[task1, task2, task3]
)

# ---------------------------
# RUN
# ---------------------------

print("🚀 Running Disaster AI...\n")
result = crew.kickoff()

print("\n✅ FINAL RESULT:\n")
print(result)

# ---------------------------
# SAVE LOCATIONS
# ---------------------------

locations = [
    {"name": "Velachery Flood", "lat": 12.98, "lng": 80.22},
    {"name": "T Nagar Flood", "lat": 13.04, "lng": 80.23},
    {"name": "Adyar Flood", "lat": 13.00, "lng": 80.25}
]

with open("locations.json", "w") as f:
    json.dump(locations, f)

print("\n📍 Locations saved!")