
from langchain.tools import tool
from data import users_data
from object import PurchaseItem
from datetime import date
from decimal import Decimal, InvalidOperation
import logging


@tool
def get_user_purchase_history(user: str) -> dict:
    """Retrieve the purchase history of a customer."""

    logging.info(f"Getting purchase history for user: {user}")

    if user not in users_data:
        return {"error": f"User {user} not found."}

    return users_data[user]


@tool
def calculate_right_refund(
    user: str,
    items: list[PurchaseItem]
) -> str:
    """Calculate the refund amount for the requested items."""

    logging.info(f"Calculating refund for user: {user}")

    if user not in users_data:
        return "Error: Customer not found."

    if not items:
        return "Error: No items provided."

    total_refund = Decimal("0.00")
    processed_items = set()

    for item in items:
        item_name = item.name

        if item_name in processed_items:
            return f"Error: Duplicate item '{item_name}' requested."

        processed_items.add(item_name)

        if item_name not in users_data[user]:
            return f"Error: Item '{item_name}' not found."

        item_price = Decimal(
            str(users_data[user][item_name]["price"])
        )

        if item_price < 0:
            return f"Error: Invalid price for item '{item_name}'."

        total_refund += item_price

    return str(total_refund)


@tool
def issue_refund_ticket(
    user: str,
    refund_amount: str
) -> str:
    """Issue a refund ticket for the customer."""

    logging.info(f"Issuing refund ticket for user: {user}")

    if user not in users_data:
        return "Error: Customer not found."

    try:
        amount = Decimal(refund_amount)

        if not amount.is_finite() or amount <= 0:
            return "Error: Invalid refund amount."

    except (InvalidOperation, ValueError):
        return "Error: Invalid refund amount."

    # TODO: Connect to the actual refund ticket system.

    return (
        f"Refund ticket issued successfully for {user}. "
        f"Amount: {amount:.2f}"
    )


@tool
def get_today_date() -> str:
    """Return today's date in YYYY-MM-DD format."""

    return date.today().isoformat()


#test all tools
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)

    # Test get_user_purchase_history
    print(get_user_purchase_history.invoke({"user": "user123"}))
    print(get_user_purchase_history.invoke({"user": "user999"}))  # Non-existent user

    # Test calculate_right_refund
    items_to_refund = [PurchaseItem(name="notebook"), PurchaseItem(name="pen")]
    print(calculate_right_refund.invoke({
        "user": "user123",
        "items": items_to_refund
    }))

    print(calculate_right_refund.invoke({
        "user": "user123",
        "items": []
    }))  # No items