
from agent import run_agent


def main():
    print("=" * 55)
    print("   AGENTIC AI-BASED INTELLIGENT TASK AUTOMATION SYSTEM")
    print("=" * 55)

    print("\nWelcome! I am your Intelligent Task Automation Agent.")
    print("I can perform calculations and provide date and time.")
    print("Type 'exit' to close the application.")

    while True:
        task = input("\nEnter your task: ").strip()

        if task.lower() == "exit":
            print("\nAgent: Thank you! Goodbye.")
            break

        if not task:
            print("Agent: Please enter a valid task.")
            continue

        try:
            result = run_agent(task)
            print("\nAgent:", result)

        except Exception as error:
            print("\nAgent: Something went wrong.")
            print("Error:", error)


if __name__ == "__main__":
    main()
