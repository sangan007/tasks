from pyspark.sql import SparkSession
from pyspark.sql.functions import lit

spark = SparkSession.builder.appName("RetailSalesETL").getOrCreate()

# Configuration for Blue-Green deployment simulation
cfg = {
    "environment": "PROD",
    "version": "2.0",
    "active_slot": "green"
}

sales_data = [("TXN01", "C001", 500.0), ("TXN02", "C002", 1200.0)]
df = spark.createDataFrame(sales_data, ["txn_id", "customer_id", "amount"]).withColumn("app_version", lit(cfg["version"]))

df.show()
print(f"Successfully executed {cfg['environment']} v{cfg['version']} on slot {cfg['active_slot']}")
