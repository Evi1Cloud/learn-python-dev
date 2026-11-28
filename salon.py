class Master:
    def __init__(self, master_id: int, name: str) -> None:
        self.master_id = master_id
        self.name = name


class Service:
    def __init__(self, service_id: int, title: str) -> None:
        self.service_id = service_id
        self.title = title


class Appointment:
    def __init__(
        self,
        appointment_id: int,
        client_name: str,
        master_id: int,
        service_id: int,
        time: str,
    ) -> None:
        self.id = appointment_id
        self.client_name = client_name
        self.master_id = master_id
        self.service_id = service_id
        self.time = time


masters = [
    Master(1, "Анна"),
    Master(2, "Игорь"),
]

services = [
    Service(1, "Стрижка"),
    Service(2, "Окрашивание"),
]

appointments: list[Appointment] = []


def get_master(master_id: int) -> Master | None:
    for master in masters:
        if master.master_id == master_id:
            return master
    return None


def get_service(service_id: int) -> Service | None:
    for service in services:
        if service.service_id == service_id:
            return service
    return None


def _fields_filled(client_name: str, time: str) -> bool:
    return bool(client_name and client_name.strip()) and bool(
        time and time.strip()
    )


def _is_working_hours(time: str) -> bool:
git reset --soft HEAD~1    try:
        hours_str, minutes_str = time.split(":")
        hours = int(hours_str)
        minutes = int(minutes_str)
    except (ValueError, AttributeError):
        return False

    if minutes < 0 or minutes > 59:
        return False

    total_minutes = hours * 60 + minutes
    return 8 * 60 <= total_minutes <= 20 * 60


def create_appointment(
    client_name: str,
    master_id: int,
    service_id: int,
    time: str,
) -> Appointment | None:
    if not _fields_filled(client_name, time):
        return None

    if not _is_working_hours(time):
        return None

    master = get_master(master_id)
    service = get_service(service_id)
    if master is None or service is None:
        return None

    appointment = Appointment(
        appointment_id=len(appointments) + 1,
        client_name=client_name,
        master_id=master.master_id,
        service_id=service.service_id,
        time=time,
    )
    appointments.append(appointment)
    return appointment
