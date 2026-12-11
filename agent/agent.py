from models import model
from object import Answer, PurchaseItem
from tools import (
    get_user_purchase_history,
    calculate_right_refund,
    get_today_date,
    issue_refund_ticket
)
from langchain.agents import create_agent
from prompts import agent_system_prompt
from langgraph.checkpoint.memory import InMemorySaver
from langchain.messages import HumanMessage
from uuid import uuid4
from dotenv import load_dotenv

load_dotenv()

# Initialize the checkpointer
memory = InMemorySaver()

# Create the agent
agent = create_agent(
    model=model,
    tools=[
        get_user_purchase_history,
        calculate_right_refund,
        get_today_date,
        issue_refund_ticket
    ],
    system_prompt=agent_system_prompt,
    response_format=Answer,
    checkpointer=memory
)


def run_conversation():

    # Create a unique ID for this conversation
    config = {
        "configurable": {
            "thread_id": str(uuid4())
        }
    }

    question = HumanMessage(
        content="I would like to request a refund"
    )

    conversation = True

    while conversation:

        response = agent.invoke(
            {"messages": [question]},
            config=config
        )

        structured_response = response["structured_response"]

        print(f"\nAgent: {structured_response.answer}")

        conversation = structured_response.conversation

        if conversation:
            user_message = input("\nUser: ")

            question = HumanMessage(
                content=user_message
            )

    print("\nConversation ended.")


#if __name__ == "__main__":
#    run_conversation()

