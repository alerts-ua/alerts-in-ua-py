from collections import Counter
from .location_data import LOCATIONS


def full_title(uid):
    title, parent = LOCATIONS[uid]
    return title if parent is None else f"{title}, {full_title(parent)}"


class LocationUidResolver:
    def __init__(self):
        counts = Counter(title for title, _ in LOCATIONS.values())
        self.uid_to_location = {
            uid: title if counts[title] == 1 else full_title(uid) for uid, (title, _) in LOCATIONS.items()
        }
        # Inverse mapping from location to UID
        self.location_to_uid = {v: k for k, v in self.uid_to_location.items()}

    def resolve_uid(self, uid):
        """Resolve location to UID."""
        return self.location_to_uid.get(uid, "Unknown UID")

    def resolve_location_title(self, uid):
        """Resolve UID to location."""
        return self.uid_to_location.get(int(uid), "Unknown location")
