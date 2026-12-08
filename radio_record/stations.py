import json
from dataclasses import dataclass


@dataclass
class Station:
    def __init__(self, name, url):
        self.name = name
        self.url = url

    def info(self):
        return f"{self.name} - {self.url}"

def load_stations(path):
    with open(path, encoding="utf_8") as f:
        data = json.load(f)
    stations = data["result"]["stations"]
    result = []
    for st in stations:
        if not st.get("stream_320"):
            continue
        result.append(Station(st["title"], st["stream_320"]))
    return result


@dataclass
class Radio:
    def __init__(self, path):
        self.stations = load_stations(path)

    def list(self):
        for i, s in enumerate(self.stations, 1):
            print(f"{i}. {s.name}")

    def get_station(self, n):
        if 1 <= n <= len(self.stations):
            return self.stations[n - 1]
        return None

    def how_many_stations(self):
        return len(self.stations)
