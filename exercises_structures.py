def main() -> None:
    cities_list = ["حائل", "الرياض", "حائل", "جدة"]
    unique_cities = set(cities_list)

    volunteer_hours = {
        "صالح": 18.0,
        "أحمد": 12.5,
        "سارة": 22.0,
    }
    volunteer_hours["صالح"] += 4.0

    print("قائمة المدن:", cities_list)
    print("المدن بدون تكرار:", unique_cities)
    print("ساعات المتطوعين:", volunteer_hours)


if __name__ == "__main__":
    main()
