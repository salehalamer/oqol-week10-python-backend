def sum_hours(sessions: list[float]) -> float:
    total = 0.0
    for hours in sessions:
        if hours < 0:
            raise ValueError("لا يمكن أن تكون الساعات سالبة.")
        total += hours
    return total


def main() -> None:
    sessions: list[float] = []
    print("أدخل ساعات كل جلسة (اكتب q للإنهاء):")
    while True:
        raw = input("> ").strip().lower()
        if raw == "q":
            break
        try:
            value = float(raw)
            if value < 0:
                print("تجاهل القيمة السالبة.")
                continue
            sessions.append(value)
        except ValueError:
            print("أدخل رقماً صحيحاً أو اكتب q.")

    print(f"إجمالي ساعات التدريب: {sum_hours(sessions):.2f}")


if __name__ == "__main__":
    main()
