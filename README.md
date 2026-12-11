# AI Agents Eval System

A customer-support refund AI agent built with LangChain and LangGraph, evaluated using DeepEval across task completion, step efficiency, tool correctness, answer correctness, argument correctness, plan quality, and plan adherence.

![AI Agents Eval System Architecture](assets/architecture.jpg)

## Project Structure

```text
.
├── agent/
│   ├── agent.py          # LangGraph agent definition and interactive loop
│   ├── data.py           # Mock user purchase history data
│   ├── models.py         # Chat model configuration (Google Gemini)
│   ├── object.py         # Pydantic structured output schemas
│   ├── prompts.py        # System prompt for the refund agent
│   └── tools.py          # Agent tools (purchase history, refund calculation, date, ticket)
├── evaluation/
│   ├── dataset.py            # DeepEval EvaluationDataset and Golden test cases
│   ├── model.py              # Judge model configuration
│   ├── task_completion.py    # TaskCompletionMetric evaluation
│   ├── step_efficiency.py    # StepEfficiencyMetric evaluation
│   ├── answer_correctness.py # AnswerCorrectnessMetric evaluation
│   ├── argument_correctness.py # ArgumentCorrectnessMetric evaluation
│   ├── plan_adherence.py     # PlanAdherenceMetric evaluation
│   ├── plan_quality.py       # PlanQualityMetric evaluation
│   ├── tool_correctness.py   # ToolCorrectnessMetric evaluation
│   └── eval_all.py           # Run all evaluation metrics together
├── pyproject.toml
└── uv.lock
```

## Setup

1. Install dependencies using `uv`:

```powershell
uv sync
```

2. Activate the virtual environment:

```powershell
.venv\Scripts\Activate.ps1
```

3. Configure environment variables in `.env`:

```env
GOOGLE_API_KEY=your_google_api_key
GROQ_API_KEY=your_groq_api_key
```

## Running the Agent

```powershell
py -c "import sys; sys.path.insert(0, 'agent'); from agent import run_conversation; run_conversation()"
```

## Running Evaluations

Run individual metric evaluations:

```powershell
py .\evaluation\task_completion.py
py .\evaluation\step_efficiency.py
py .\evaluation\answer_correctness.py
py .\evaluation\argument_correctness.py
py .\evaluation\plan_adherence.py
py .\evaluation\plan_quality.py
py .\evaluation\tool_correctness.py
```

Or run all metrics together:

```powershell
py .\evaluation\eval_all.py
```
