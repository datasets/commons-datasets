"""The Auto MPG cars with a header row and words for codes, and the average by model year. Needs pandas. Run from the entry folder."""
import io, json, sys, urllib.request
import pandas as pd
def fetch(u): return io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=600).read())
def src(u, i=1): return open(sys.argv[i], "rb") if len(sys.argv) > i else fetch(u)
def save(d, p, **k): d.to_csv(p, index=False, lineterminator="\n", **k)
import zipfile
z = zipfile.ZipFile(src("https://archive.ics.uci.edu/static/public/9/auto+mpg.zip"))
d = pd.read_csv(z.open("auto-mpg.data"), sep=r"\s+", header=None, na_values="?", names=["miles_per_gallon", "cylinders", "engine_cubic_inches", "horsepower", "weight_lb", "seconds_to_60_mph", "model_year", "maker_from", "car"])
d["model_year"] += 1900; d["maker_from"] = d.maker_from.map({1: "United States", 2: "Europe", 3: "Japan"}); d["horsepower"] = d.horsepower.astype("Int64"); d["weight_lb"] = d.weight_lb.astype(int)
save(d[["car", "model_year", "maker_from", "miles_per_gallon", "cylinders", "engine_cubic_inches", "horsepower", "weight_lb", "seconds_to_60_mph"]], "data/cars.csv")
y = d.groupby("model_year").agg(cars=("car", "size"), average_miles_per_gallon=("miles_per_gallon", "mean"), average_weight_lb=("weight_lb", "mean")).round({"average_miles_per_gallon": 1, "average_weight_lb": 0}).reset_index(); y["average_weight_lb"] = y.average_weight_lb.astype(int); save(y, "data/average-by-year.csv")
print(len(d), d.isna().sum().to_dict(), d.duplicated(["car", "model_year"]).sum(), d.car.nunique()); print(y.to_string()); print(d.maker_from.value_counts().to_dict(), d.groupby("maker_from").miles_per_gallon.mean()); print(d.nlargest(3, "miles_per_gallon")); print(d.pivot_table(index="model_year", columns="maker_from", values="miles_per_gallon").round(1))
