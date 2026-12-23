def classify_hours(hours: float) -> str:
    if hours < 0:
        return "قيمة غير صالحة"
    if hours < 10:
        return "بداية جيدة"
    if hours < 30:
        return "متوسط"
    return "متميز"


def main() -> None:
    name = input("أدخل اسم المتدرب: ").strip() or "متدرب"
    city = input("أدخل المدينة: ").strip() or "حائل"
    try:
        hours = float(input("أدخل عدد ساعات التدريب: "))
    except ValueError:
        print("إدخال غير صحيح، سيتم اعتبار الساعات 0.")
        hours = 0.0

    level = classify_hours(hours)
    print(f"المتدرب: {name} | المدينة: {city} | المستوى: {level}")


if __name__ == "__main__":
    main()
