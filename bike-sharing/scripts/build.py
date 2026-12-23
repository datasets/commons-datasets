"""Hourly bike hires in Washington DC with the weather, 2011 and 2012, with codes put into words, and the average day. Needs pandas. Run from the entry folder."""
import io, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return sys.argv[i] if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
import zipfile
z = zipfile.ZipFile(src("https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip")); d = pd.read_csv(z.open("hour.csv"))
d["season"] = d.season.map({1: "Winter", 2: "Spring", 3: "Summer", 4: "Autumn"}); d["weather"] = d.weathersit.map({1: "Clear or partly cloudy", 2: "Mist or cloud", 3: "Light rain or snow", 4: "Heavy rain or snow"})
d["working_day"] = d.workingday.map({1: "true", 0: "false"}); d["is_holiday"] = d.holiday.map({1: "true", 0: "false"}); d["temperature_c"] = (d.temp * 47 - 8).round(1); d["feels_like_c"] = (d.atemp * 66 - 16).round(1); d["humidity_percent"] = (d.hum * 100).round().astype(int); d["wind_kmh"] = (d.windspeed * 67).round(1)
d[["temperature_c", "feels_like_c"]] += 0.0
d = d.drop(columns="holiday").rename(columns=dict(is_holiday="holiday", dteday="date", hr="hour", casual="casual_riders", registered="registered_riders", cnt="hires"))
save(d[["date", "hour", "season", "holiday", "working_day", "weather", "temperature_c", "feels_like_c", "humidity_percent", "wind_kmh", "casual_riders", "registered_riders", "hires"]], "data/hires-by-hour.csv")
a = d.groupby(["working_day", "hour"]).hires.mean().round().astype(int).unstack(0).rename(columns={"true": "working_days", "false": "weekends_and_holidays"}).reset_index(); a.columns.name = None; save(a, "data/average-day.csv")
l = a.melt("hour", var_name="kind_of_day", value_name="hires"); l["kind_of_day"] = l.kind_of_day.map({"working_days": "Working days", "weekends_and_holidays": "Weekends and holidays"}); save(l.sort_values(["kind_of_day", "hour"]), "data/average-day.csv")
print(len(d), d.hires.sum(), d.groupby(d.date.str[:4]).hires.sum(), d.temperature_c.describe(), d.groupby("weather").hires.agg(["mean", "size"]), d.groupby("season").temperature_c.mean()); print(z.read("Readme.txt").decode("latin1")[1200:5200])
