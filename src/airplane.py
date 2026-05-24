class Aeroplane:
    def __init__(self, callsign: str, origin_country: str, velocity: float, baro_altitude: float):
        self.callsign = str(callsign or "N/A")
        self.origin_country = str(origin_country or "Unknown")
        self.__velocity = float(velocity or 0.0)
        self.baro_altitude = float(baro_altitude or 0.0)

    def __lt__(self, other):
        return self.baro_altitude < other.baro_altitude

    @classmethod
    def cast_to_object_list(cls, states):
        if not states: return []
        return [cls(s[1], s[2], s[9], s[7]) for s in states if s[1]]

    def compare_speed(self, other):
        return self.__velocity < other.__velocity

    def to_dict(self):
        return {"callsign": self.callsign, "country": self.origin_country,
                "velocity": self.__velocity, "altitude": self.baro_altitude}