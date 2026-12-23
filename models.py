from dataclasses import dataclass, field


@dataclass
class Event:
    event_id: int
    title: str
    city: str
    capacity: int
    registered_volunteers: list[str] = field(default_factory=list)

    def register_volunteer(self, volunteer_name: str) -> bool:
        if len(self.registered_volunteers) >= self.capacity:
            return False
        if volunteer_name not in self.registered_volunteers:
            self.registered_volunteers.append(volunteer_name)
        return True


@dataclass
class Volunteer:
    volunteer_id: int
    name: str
    city: str
    hours_logged: float = 0.0

    def log_hours(self, hours: float) -> None:
        if hours < 0:
            raise ValueError("عدد الساعات لا يمكن أن يكون سالباً.")
        self.hours_logged += hours


if __name__ == "__main__":
    event = Event(1, "ملتقى عقول التطوعي", "حائل", capacity=2)
    vol = Volunteer(101, "صالح", "حائل")
    print("تم التسجيل:", event.register_volunteer(vol.name))
    vol.log_hours(5.0)
    print(f"ساعات {vol.name}: {vol.hours_logged}")
