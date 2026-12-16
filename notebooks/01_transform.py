# Databricks notebook source
from pyspark.sql import functions as F

dbutils.widgets.text("storage_account", "")
dbutils.widgets.text("container", "olympics-data")
account = dbutils.widgets.get("storage_account")
container = dbutils.widgets.get("container")
assert account, "Provide the ADLS storage account name"
base = f"abfss://{container}@{account}.dfs.core.windows.net"

names = ["athletes", "coaches", "entriesgender", "medals", "teams"]
frames = {name: spark.read.option("header", True).option("inferSchema", True)
          .csv(f"{base}/raw/{name}.csv") for name in names}
entries = frames["entriesgender"]
for name in ["Female", "Male", "Total"]:
    entries = entries.withColumn(name, F.col(name).cast("int"))
frames["entriesgender"] = entries
medals = frames["medals"]
top_gold_medal_countries = medals.orderBy(F.col("Gold").desc()).select("TeamCountry", "Gold")
average_entries_by_gender = entries.withColumn(
    "Avg_Female", F.when(F.col("Total") > 0, F.col("Female") / F.col("Total"))
).withColumn("Avg_Male", F.when(F.col("Total") > 0, F.col("Male") / F.col("Total")))
display(top_gold_medal_countries)
display(average_entries_by_gender)
for name, frame in frames.items():
    frame.repartition(1).write.mode("overwrite").option("header", True).csv(f"{base}/transformed/{name}")
