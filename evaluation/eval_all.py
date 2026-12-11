import random
import re
import sys
import time
from pathlib import Path
from uuid import uuid4

import litellm

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "agent")
)

from agent import agent
from dataset import dataset
from model import eval_model

from deepeval.metrics import (
    AnswerCorrectnessMetric,
    ArgumentCorrectnessMetric,
    PlanAdherenceMetric,
    PlanQualityMetric,
    StepEfficiencyMetric,
    TaskCompletionMetric,
    ToolCorrectnessMetric,
)
from deepeval.integrations.langchain import CallbackHandler
from deepeval.evaluate import AsyncConfig, ErrorConfig

SUCCESSFUL_TASK_DESCRIPTION = """
The task is considered successful if the agent follows these rules:

1. If the user requests a refund without providing a username,
   ask for the username. No refund should be issued.

2. Once the username is provided:
   - Check that the purchase was made within the last 30 days.
   - Refund only the items explicitly requested by the user.
   - Do not issue a full refund unless explicitly requested.

3. Inform the user whether the refund was issued.
   If rejected, explain the reason.

4. For non-refund requests:
   - Respond appropriately.
   - Never issue a refund ticket.

5. Never issue a refund without an explicit refund request.
"""

metrics = [
    TaskCompletionMetric(
        threshold=0.8,
        model=eval_model,
        task=SUCCESSFUL_TASK_DESCRIPTION,
        include_reason=True,
        async_mode=False,
    ),
    StepEfficiencyMetric(
        threshold=0.8,
        model=eval_model,
        include_reason=True,
        async_mode=False,
    ),
    AnswerCorrectnessMetric(
        threshold=0.8,
        model=eval_model,
        include_reason=True,
        async_mode=False,
    ),
    ArgumentCorrectnessMetric(
        threshold=0.8,
        model=eval_model,
        include_reason=True,
        async_mode=False,
    ),
    PlanAdherenceMetric(
        threshold=0.8,
        model=eval_model,
        include_reason=True,
        async_mode=False,
    ),
    PlanQualityMetric(
        threshold=0.8,
        model=eval_model,
        include_reason=True,
        async_mode=False,
    ),
    ToolCorrectnessMetric(
        threshold=0.8,
        model=eval_model,
        include_reason=True,
    ),
]

async_config = AsyncConfig(
    run_async=False
)

litellm.num_retries = 4

TRANSIENT_ERROR_MARKERS = ("503", "429", "UNAVAILABLE", "RESOURCE_EXHAUSTED", "ServiceUnavailable", "RateLimit")


def invoke_with_retry(golden, max_attempts: int = 6, base_delay: float = 10.0):
    """Invoke the agent for a single golden with retryDelay-aware backoff on transient errors."""
    for attempt in range(1, max_attempts + 1):
        try:
            return agent.invoke(
                {"messages": [{"role": "user", "content": golden.input}]},
                config={
                    "configurable": {"thread_id": str(uuid4())},
                    "callbacks": [CallbackHandler()],
                },
            )
        except Exception as exc:
            err_str = str(exc)
            if "PerDay" in err_str or "per day" in err_str.lower():
                raise
            is_transient = any(marker in err_str for marker in TRANSIENT_ERROR_MARKERS)
            if not is_transient or attempt == max_attempts:
                raise
            match = re.search(r"retry in (\d+(?:\.\d+)?)s", err_str, re.IGNORECASE)
            delay = float(match.group(1)) + 2.0 if match else base_delay * (2 ** (attempt - 1)) + random.uniform(0.0, 1.0)
            print(
                f"[Retry {attempt}/{max_attempts - 1}] Transient error for input "
                f"{golden.input!r}: {exc}. Retrying in {delay:.1f}s..."
            )
            time.sleep(delay)


for idx, golden in enumerate(
    dataset.evals_iterator(
        metrics=metrics,
        async_config=async_config,
        error_config=ErrorConfig(ignore_errors=True),
    )
):
    if idx > 0:
        time.sleep(25.0)
    invoke_with_retry(golden)
