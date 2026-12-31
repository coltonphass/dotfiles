#!/usr/bin/env python3
"""Current weather from MET Norway, using the location saved for the COSMIC weather applet."""
import json, os, time, urllib.request

CONF = os.path.expanduser("~/.config/cosmic/io.github.cosmic_utils.weather-applet/v1/")
CACHE = os.path.expanduser("~/.cache/waybar-weather.json")
ICONS = [("thunder", "\uf0e7"), ("snow", "\uf2dc"), ("sleet", "\uf2dc"), ("rain", "\uf043"), ("fog", "\uf0c2"),
         ("partlycloudy", "\uf0c2"), ("cloudy", "\uf0c2"), ("night", "\uf186"), ("clearsky", "\uf185"), ("fair", "\uf185")]

def fetch():
    lat, lon = (round(float(open(CONF + k).read()), 2) for k in ("latitude", "longitude"))
    req = urllib.request.Request(f"https://api.met.no/weatherapi/locationforecast/2.0/compact?lat={lat}&lon={lon}",
                                 headers={"User-Agent": "waybar-weather-script/1.0"})
    with urllib.request.urlopen(req, timeout=10) as r:
        d = json.load(r)["properties"]["timeseries"][0]["data"]
    return {"c": d["instant"]["details"]["air_temperature"], "wind": d["instant"]["details"]["wind_speed"],
            "code": d["next_1_hours"]["summary"]["symbol_code"], "t": time.time()}

try:
    w = fetch()
    with open(CACHE, "w") as f:
        json.dump(w, f)
except Exception:
    try:
        w = json.load(open(CACHE))
        if time.time() - w["t"] > 10800:
            w = None
    except Exception:
        w = None
if w:
    code = w["code"]
    icon = next((i for k, i in ICONS if k in code), "\uf0c2")
    print(json.dumps({"text": f"{icon}  {w['c'] * 9 / 5 + 32:.0f}°F",
                      "tooltip": f"{code.split('_')[0]}\nWind {w['wind'] * 2.237:.0f} mph\nData: MET Norway"}))
else:
    print(json.dumps({"text": "", "tooltip": "Weather unavailable"}))
