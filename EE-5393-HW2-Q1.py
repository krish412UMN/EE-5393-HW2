def fibonacci_crn(start_prev, start_curr, steps=11):
    prev = start_prev
    curr = start_curr
    history = [(0, prev, curr)]

    for step in range(1, steps + 1):
        next_val = prev + curr
        prev, curr = curr, next_val
        history.append((step, prev, curr))

    return history


def print_history(history, title):
    print("=" * 50)
    print(title)
    print("=" * 50)
    print(f"{'Step':<6}{'Previous':<12}{'Current':<12}")
    print("-" * 30)

    for step, prev, curr in history:
        print(f"{step:<6}{prev:<12}{curr:<12}")

    final_step, final_prev, final_curr = history[-1]
    print("-" * 30)
    print(f"After {final_step} steps, output = {final_curr}")
    print()


def main():
    steps = 11

    history1 = fibonacci_crn(0, 1, steps)
    print_history(history1, "Case 1: Start = (0, 1)")

    history2 = fibonacci_crn(3, 7, steps)
    print_history(history2, "Case 2: Start = (3, 7)")


if __name__ == "__main__":
    main()
