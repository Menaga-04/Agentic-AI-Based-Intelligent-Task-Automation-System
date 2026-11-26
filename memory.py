
import json
import os

MEMORY_FILE = "agent_memory.json"


def save_memory(task, result):
    """Stores the user's task and the agent's result."""

    history = []

    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as file:
                history = json.load(file)
        except (json.JSONDecodeError, OSError):
            history = []

    history.append({
        "task": task,
        "result": result
    })

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


def show_memory():
    """Displays previously stored tasks."""

    if not os.path.exists(MEMORY_FILE):
        return "No previous tasks have been stored yet."

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

        if not history:
            return "No previous tasks have been stored yet."

        output = ["Previous Task History:"]

        for number, item in enumerate(history, start=1):
            output.append(
                f"{number}. Task: {item['task']}\n"
                f"   Result: {item['result']}"
            )

        return "\n".join(output)

    except (json.JSONDecodeError, OSError):
        return "Unable to read previous task history."
