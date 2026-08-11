from orchestra.orchestrator import run_orchestra


def main():

    print("\n" + "=" * 60)
    print("       AI OPERATIONS TRANSFORMATION COPILOT")
    print("=" * 60)

    print("\nEnter your business problem.")
    print("Example:")
    print("Why are our financial operations underperforming?")

    question = input("\nYour question: ").strip()

    if not question:
        print("\nPlease enter a valid question.")
        return

    print("\n" + "-" * 60)
    print("Analyzing your business problem...")
    print("-" * 60)

    try:

        result = run_orchestra(question)

        print("\n" + "=" * 60)
        print("             FINAL TRANSFORMATION REPORT")
        print("=" * 60)

        print(result)

        print("\n" + "=" * 60)
        print("Analysis completed.")
        print("=" * 60)

    except Exception as e:

        print("\n" + "=" * 60)
        print("ERROR")
        print("=" * 60)

        print(f"\n{type(e).__name__}: {e}")

        print("\nCheck the component mentioned in the error.")


if __name__ == "__main__":
    main()
