def simulate_biquad(inputs):
    s_nm1 = 0.0
    s_nm2 = 0.0
    history = []

    for cycle, x in enumerate(inputs, start=1):
        s_n = x + (s_nm1 / 8.0) + (s_nm2 / 8.0)
        y_n = (s_n / 8.0) + (s_nm1 / 8.0) + (s_nm2 / 8.0)

        history.append({
            "cycle": cycle,
            "x": x,
            "s[n-2]": s_nm2,
            "s[n-1]": s_nm1,
            "s[n]": s_n,
            "y[n]": y_n
        })

        s_nm2 = s_nm1
        s_nm1 = s_n

    return history


def print_results(history):
    print(f"{'Cycle':<8}{'X':<10}{'s[n-2]':<14}{'s[n-1]':<14}{'s[n]':<16}{'Y':<16}")
    print("-" * 78)
    for row in history:
        print(
            f"{row['cycle']:<8}"
            f"{row['x']:<10.6f}"
            f"{row['s[n-2]']:<14.6f}"
            f"{row['s[n-1]']:<14.6f}"
            f"{row['s[n]']:<16.6f}"
            f"{row['y[n]']:<16.6f}"
        )

    print("\nOutput sequence Y:")
    print([row["y[n]"] for row in history])


if __name__ == "__main__":
    inputs = [100, 5, 500, 20, 250]
    history = simulate_biquad(inputs)
    print_results(history)
