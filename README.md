Deterministic Reflection Agent
Overview

This project implements a deterministic, tree-based reflection system that guides users through an end-of-day self-assessment.
The system is designed to simulate a structured conversation using a predefined decision tree without relying on any Large Language Models (LLMs) at runtime.
The primary goal is to enable consistent, auditable, and psychologically grounded reflection through a fully deterministic flow.

Key Features

Deterministic execution (same inputs produce the same outputs)
No LLM usage at runtime
Fully structured decision tree representation
Fixed-option questions (no free-text input)
Signal-based state tracking across three psychological axes
Dynamic text interpolation using stored responses
Clear separation between data (tree) and execution (agent)

Psychological Framework

The reflection system is built around three sequential axes:

Locus of Control
Identifies whether users attribute outcomes to their own actions or external factors.

Contribution vs Entitlement
Evaluates whether users focus on what they contributed or what they expected to receive.

Radius of Concern
Measures whether users think in terms of self, team, or broader impact.

Each axis builds on the previous one, forming a coherent reflection journey.

Project Structure
deterministic-reflection-agent/

├── README.md
├── write-up.md
├── tree/
│   ├── reflection-tree.json
│   └── tree-diagram.md
├── agent/
│   └── reflection_agent.py
├── transcripts/
│   ├── persona1.md
│   └── persona2.md

How It Works
The system is driven by a structured decision tree defined in a JSON file.

Node Types
start – Initializes the session
question – Presents a question with fixed options
decision – Routes flow based on selected answers
reflection – Displays contextual insights
bridge – Transitions between axes
summary – Provides final synthesis
end – Closes the session  

Execution Flow
The agent loads the tree from a JSON file
Each node is processed sequentially
User selections determine the next node via decision rules
Signals are accumulated to track tendencies across axes
Reflections and summary are generated using interpolation

How to Run
Prerequisites
Python 3.x installed

Steps
cd agent
python reflection_agent.py
Deterministic Design Principles
No randomness or probabilistic behavior
No runtime text generation
All paths are predefined and traceable
Every input maps to a known output
This ensures consistency, reliability, and auditability.
Use of AI During Development
AI tools were used only during the design phase for:

Brainstorming question variations
Refining wording for clarity
Validating psychological alignment

All final content was manually curated and structured to ensure:

Deterministic execution 

Clear branching logic
No dependency on AI at runtime 

Sample Outputs

Two sample transcripts are included in the /transcripts folder:

Persona 1 – External, entitled, self-focused profile
Persona 2 – Internal, contributing, other-focused profile

These demonstrate how different inputs produce distinct reflection paths.

Future Improvements 

Web-based user interface
Session history and analytics
Deeper branching for nuanced behaviors
Adaptive questioning based on historical patterns
Conclusion

This project demonstrates how structured decision trees can encode psychological insights into a deterministic system. By combining clear data structures with thoughtful question design, the system enables meaningful reflection without relying on generative AI.
