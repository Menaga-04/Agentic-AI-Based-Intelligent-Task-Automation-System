
from tools import calculator, get_date_time
from memory import save_memory, show_memory


def run_agent(task):
    """
    Understand the user's task,
    select a suitable tool and execute it.
    """

    print("\nAgent: Understanding your task...")

    task_lower = task.lower()

    # Task planning and tool selection
    if any(word in task_lower for word in
           ["calculate", "add", "subtract", "multiply",
            "divide", "plus", "minus"]):

        print("Agent: Selecting Calculator Tool...")
        result = calculator(task)

    elif any(word in task_lower for word in
             ["date", "time", "today", "day"]):

        print("Agent: Selecting Date and Time Tool...")
        result = get_date_time()

    elif "memory" in task_lower or "history" in task_lower:
        print("Agent: Retrieving stored memory...")
        result = show_memory()

    else:
        result = (
            "I can currently perform calculations and provide "
            "the current date and time. Please try one of those tasks."
        )

    # Store the task and result
    save_memory(task, result)

    print("Agent: Task execution completed.")

    return result
