from pyspark.sql import SparkSession
from pyspark.sql.functions import lit
import json, sys

spark = SparkSession.builder.appName("RetailSalesETL").getOrCreate()
config_path = sys.argv[1] if len(sys.argv) > 1 else "config/dev.json"

with open(config_path, "r") as f:
    cfg = json.load(f)

sales_data = [("TXN01", "C001", 500.0), ("TXN02", "C002", 1200.0)]
df = spark.createDataFrame(sales_data, ["txn_id", "customer_id", "amount"]).withColumn("app_version", lit(cfg["version"]))
print(f"Executed {cfg['environment']} v{cfg['version']} on slot {cfg['active_slot']}")
