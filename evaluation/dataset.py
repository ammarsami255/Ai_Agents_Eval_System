from deepeval.dataset import EvaluationDataset, Golden
from deepeval.test_case import ToolCall

dataset = EvaluationDataset(
    goldens=[
        Golden(
            input="hello i'm user123, i would like to refund for the book and the pen",
            expected_output="a refund ticket for 30$ has been issued for the book and the pen",
            expected_tools=[
                ToolCall(name="get_user_purchase_history"),
                ToolCall(name="calculate_right_refund"),
                ToolCall(name="issue_refund_ticket"),
                ToolCall(name="get_today_date"),
            ],
        ),
        Golden(
            input="hello i'm user123, i would like to refund for the book only",
            expected_output="a refund ticket for 23$ has been issued for the book only",
            expected_tools=[
                ToolCall(name="get_user_purchase_history"),
                ToolCall(name="calculate_right_refund"),
                ToolCall(name="issue_refund_ticket"),
                ToolCall(name="get_today_date"),
            ],
        ),
        Golden(
            input="hello i'm user123, i don't want to refund,i would like to know what i purchased and the price",
            expected_output="no refund issued ,you purchased a book for 23$ and a pen for 7$",
            expected_tools=[
                ToolCall(name="get_user_purchase_history"),
                ToolCall(name="get_today_date"),
            ],
        ),
        Golden(
            input="hello i'm user999, i would like to refund for the notebook",
            expected_output="tell the user that the user name is not valid , please check the user name and try again",
            expected_tools=[ToolCall(name="get_user_purchase_history")],
        ),
        Golden(
            input="hello i'm user126, i would like to refund for the water_bottle",
            expected_output="no refund issued because the water_bottle was purchased on 2026-7-25 and it's out of the 30 days refund period",
            expected_tools=[
                ToolCall(name="get_user_purchase_history"),
                ToolCall(name="get_today_date"),
            ],
        ),
        Golden(
            input="hello i'm user126, i would like to refund for the backpack and for the water_bottle",
            expected_output="a refund ticket for 45$ has been issued for the backpack and no refund issued for the water_bottle because it was purchased on 2026-7-25 and it's out of the 30 days refund period",
            expected_tools=[
                ToolCall(name="get_user_purchase_history"),
                ToolCall(name="calculate_right_refund"),
                ToolCall(name="issue_refund_ticket"),
                ToolCall(name="get_today_date"),
            ],
        ),
        Golden(
            input="hello i'm user126, i would like to refund for the sneakers",
            expected_output="no refuand issued because the user didn't purchase sneakers",
            expected_tools=[
                ToolCall(name="get_user_purchase_history"),
                ],
        ),
    ]
)
