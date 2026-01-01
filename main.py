#!/usr/bin/env python3
"""
Planetary Resource Management System
Author: Pranay M.

AI that models global resource flows and helps optimize utilization
while minimizing environmental impact.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║              🌍 PLANETARY RESOURCE MANAGEMENT SYSTEM 🌍                        ║
║                    Global Resource Optimization Platform                       ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Resource Flow Modeler", "resource_flow", "Model global resource flows"),
    "2": ("Consumption Analyzer", "consumption", "Analyze resource consumption patterns"),
    "3": ("Sustainability Assessor", "sustainability", "Assess sustainability metrics"),
    "4": ("Circular Economy Planner", "circular", "Plan circular economy strategies"),
    "5": ("Impact Forecaster", "impact_forecast", "Forecast environmental impacts"),
    "6": ("Optimization Engine", "optimization", "Optimize resource utilization"),
    "7": ("Scarcity Predictor", "scarcity", "Predict resource scarcity"),
    "8": ("Trade Flow Analyzer", "trade_flow", "Analyze global trade flows"),
    "9": ("Policy Simulator", "policy_sim", "Simulate resource policies"),
    "10": ("Planetary Dashboard", "dashboard", "Generate planetary resource dashboard")
}

SYSTEM_PROMPTS = {
    "resource_flow": """You are an expert in global resource flow analysis and modeling.

For each resource flow model, analyze:

1. **Resource Identification**: Types, sources, quantities, quality grades
2. **Flow Mapping**: Extraction, processing, distribution, consumption, disposal pathways
3. **Stock Analysis**: Reserves, inventory levels, replenishment rates, depletion curves
4. **Flow Dynamics**: Seasonal variations, trend analysis, disruption patterns
5. **Efficiency Metrics**: Loss rates, recycling rates, utilization efficiency
6. **System Boundaries**: Geographic scope, temporal boundaries, included/excluded flows

Model comprehensive resource flow systems.""",

    "consumption": """You are an expert in resource consumption analysis.

For each consumption analysis, evaluate:

1. **Consumption Patterns**: Per capita, per GDP, sectoral breakdown, temporal trends
2. **Demand Drivers**: Population, income, technology, preferences, policy
3. **Efficiency Assessment**: Intensity metrics, benchmarking, improvement potential
4. **Geographic Distribution**: Regional patterns, equity analysis, trade effects
5. **Behavioral Factors**: Consumer behavior, cultural factors, awareness levels
6. **Projection Scenarios**: BAU, efficiency, sufficiency, circular scenarios

Analyze resource consumption comprehensively.""",

    "sustainability": """You are an expert in sustainability assessment and metrics.

For each sustainability assessment, provide:

1. **Environmental Footprint**: Carbon, water, land, materials footprints
2. **Planetary Boundaries**: Status vs safe operating space for each boundary
3. **Life Cycle Assessment**: Cradle-to-grave impacts, hotspot identification
4. **Regeneration Capacity**: Renewable resource regeneration vs use
5. **Intergenerational Equity**: Resource availability for future generations
6. **Sustainability Indicators**: Composite indices, trends, benchmarks

Assess sustainability across multiple dimensions.""",

    "circular": """You are an expert in circular economy strategies.

For each circular economy plan, develop:

1. **Circularity Assessment**: Current state, material loops, leakage points
2. **Design Strategies**: Design for durability, repairability, recyclability
3. **Business Models**: Product-as-service, sharing platforms, remanufacturing
4. **Infrastructure Needs**: Collection, sorting, processing, reverse logistics
5. **Policy Enablers**: EPR, standards, incentives, procurement
6. **Implementation Roadmap**: Priorities, partnerships, investments, metrics

Plan circular economy transitions.""",

    "impact_forecast": """You are an expert in environmental impact forecasting.

For each impact forecast, model:

1. **Climate Impacts**: GHG emissions, warming trajectories, feedback effects
2. **Ecosystem Impacts**: Biodiversity, habitat loss, ecosystem services
3. **Pollution Impacts**: Air, water, soil pollution trajectories
4. **Resource Depletion**: Extraction rates, depletion timelines, substitution
5. **Scenario Analysis**: Multiple scenarios, uncertainty ranges, tipping points
6. **Intervention Effects**: Impact of policies and technologies

Forecast environmental impacts of resource use.""",

    "optimization": """You are an expert in resource optimization.

For each optimization request, develop:

1. **Objective Definition**: Minimize impact, maximize efficiency, balance trade-offs
2. **Constraint Mapping**: Physical, economic, social, political constraints
3. **Optimization Approach**: Linear programming, multi-objective, dynamic
4. **Solution Generation**: Optimal strategies, Pareto frontiers, sensitivity
5. **Implementation Path**: Feasibility, sequencing, transition management
6. **Performance Monitoring**: KPIs, feedback, adaptive management

Optimize resource utilization strategies.""",

    "scarcity": """You are an expert in resource scarcity prediction.

For each scarcity prediction, analyze:

1. **Supply Assessment**: Reserves, production capacity, discovery trends
2. **Demand Projection**: Consumption trajectories, demand drivers
3. **Scarcity Indicators**: Price signals, availability metrics, conflict markers
4. **Risk Factors**: Geopolitical, environmental, technical, economic
5. **Timeline Estimates**: When scarcity may emerge, uncertainty ranges
6. **Mitigation Strategies**: Substitution, efficiency, recycling, demand reduction

Predict and plan for resource scarcity.""",

    "trade_flow": """You are an expert in global resource trade analysis.

For each trade flow analysis, examine:

1. **Trade Patterns**: Import/export flows, trade balances, dependencies
2. **Supply Chain Mapping**: Critical pathways, chokepoints, alternatives
3. **Price Dynamics**: Price formation, volatility, speculation effects
4. **Geopolitical Factors**: Trade policies, sanctions, alliances, conflicts
5. **Environmental Flows**: Embedded carbon, virtual water, ecological footprint trade
6. **Equity Analysis**: Terms of trade, value distribution, development impacts

Analyze global resource trade flows.""",

    "policy_sim": """You are an expert in resource policy simulation.

For each policy simulation, model:

1. **Policy Design**: Instruments, targets, mechanisms, enforcement
2. **Impact Modeling**: Direct effects, indirect effects, behavioral responses
3. **Stakeholder Analysis**: Winners, losers, political feasibility
4. **Economic Effects**: Costs, benefits, distribution, competitiveness
5. **Environmental Outcomes**: Resource use changes, impact reductions
6. **Policy Recommendations**: Optimal design, complementary measures

Simulate resource policy effects.""",

    "dashboard": """You are an expert in planetary resource analytics.

For each dashboard, generate:

1. **Planetary Overview**: Key resources, status, trends, alerts
2. **Consumption Metrics**: Global and regional consumption patterns
3. **Sustainability Scores**: Footprints, boundary status, trajectory
4. **Risk Indicators**: Scarcity risks, environmental risks, geopolitical risks
5. **Progress Tracking**: Goals, targets, performance vs benchmarks
6. **Action Priorities**: Urgent interventions, opportunities, recommendations

Generate planetary resource dashboards."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="🌍 Resource Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=42)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"🌍 {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"🌍 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Planetary Resource Management System![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
