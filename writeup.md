1. Overview

This project implements a deterministic, tree-based reflection system designed to guide employees through an end-of-day self-assessment. The system avoids any use of LLMs at runtime and instead relies on a structured decision tree composed of predefined questions, options, and transitions.

The objective is to enable consistent, auditable, and psychologically grounded reflection through a controlled conversational flow.

2. Design Approach

The design process began by translating abstract psychological constructs into concrete, answerable questions. Rather than directly asking users to evaluate themselves, the system uses situational prompts that reflect real workplace experiences.

Each question is designed to:

Be easy to understand after a workday
Avoid abstract psychological terminology
Encourage honest self-assessment through behavior-based choices

The overall interaction is structured as a guided conversation rather than a survey, ensuring that each step builds context for the next.

3. Psychological Foundations

The reflection tree is structured around three key psychological axes:

3.1 Locus of Control

This axis distinguishes between internal and external attribution of outcomes. Questions are designed to identify whether users perceive themselves as active agents or passive recipients of events.

3.2 Contribution vs Entitlement

This axis captures whether the user’s focus is on what they contributed versus what they expected or received. The goal is to surface patterns of discretionary effort and ownership.

3.3 Radius of Concern

This axis measures the breadth of the user’s perspective — whether their focus remains self-centered or extends to team members, stakeholders, or end users.

Each axis is introduced sequentially, allowing insights from earlier stages to influence reflection in later stages.

4. Tree Structure and Branching Logic

The system is implemented as a hierarchical decision tree with the following node types:

Start
Question
Decision
Reflection
Bridge
Summary
End

Branching is handled deterministically using:

Fixed options for every question
Decision rules that map answers to specific nodes
Signals that increment counters for each axis

For example, selecting an option associated with internal locus increments a corresponding counter. At reflection points, the dominant tendency is evaluated and used to determine the appropriate response.

This ensures that:

Every path is traceable
The same inputs always produce the same outputs
No runtime interpretation or ambiguity exists

5. State Management

The system maintains a simple state consisting of:

User responses mapped to node IDs
Axis-wise signal counts (e.g., internal vs external)

This state enables:

Conditional branching based on dominant tendencies
Dynamic interpolation of reflection and summary text

All computations are rule-based and do not rely on probabilistic or learned models.

6. Reflection Design

Reflections are pre-written templates that reframe user responses without judgment. The tone is intentionally neutral and supportive, avoiding moralizing or prescriptive language.

Instead of evaluating the user, reflections:

Highlight patterns in behavior
Encourage awareness of choices
Suggest perspective shifts indirectly

This approach aligns with the goal of guiding self-discovery rather than enforcing conclusions.

7. Design Trade-offs

Several trade-offs were made during development:

Depth vs Simplicity:
The tree avoids excessive branching to maintain readability and usability within a short session.
Clarity vs Coverage:
Options are limited to 3–5 per question to ensure clear distinctions without overwhelming the user.
Determinism vs Personalization:
Personalization is achieved through structured signals and interpolation rather than dynamic generation.

8. Controlling AI Usage and Hallucination

AI tools were used only during the design phase for ideation and refinement. To ensure reliability:

All generated content was manually reviewed and rewritten where necessary
Generic or overly abstract suggestions were discarded
All final questions, options, and reflections were explicitly defined in the tree

Guardrails implemented:

No free-text input from users
No runtime generation of responses
Fully predefined and verifiable decision paths

This ensures that the system remains deterministic and free from hallucination risks.

9. Alignment with Requirements

The final solution satisfies all assignment constraints:

Fully deterministic execution
No LLM usage at runtime
Structured, readable tree representation
Fixed-option questions only
Complete coverage of all three psychological axes
Signal-based state tracking and summary generation

10. Future Improvements

With additional time, the system could be enhanced by:

Expanding the tree for deeper behavioral granularity
Introducing adaptive question paths based on past sessions
Adding a user interface for improved interaction
Incorporating longitudinal tracking of reflection patterns

11. Conclusion

This project demonstrates how abstract psychological principles can be translated into a deterministic system that guides meaningful reflection. By combining structured design with behavioral insights, the system provides a consistent and scalable approach to personal and organizational growth.