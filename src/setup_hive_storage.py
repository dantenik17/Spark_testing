from pathlib import Path

from pyspark.sql import SparkSession


def create_spark_session(app_name: str = "PySparkHiveSetup") -> SparkSession:
    warehouse_dir = str(Path.cwd() / "hdfs_warehouse")
    spark = (
        SparkSession.builder.master("local[*]")
        .appName(app_name)
        .config("spark.sql.warehouse.dir", warehouse_dir)
        .enableHiveSupport()
        .getOrCreate()
    )
    return spark


def create_database_and_tables(spark: SparkSession) -> None:
    warehouse_dir = Path.cwd() / "hdfs_warehouse"
    db_path = warehouse_dir / "spark_db.db"

    spark.sql(
        f"CREATE DATABASE IF NOT EXISTS spark_db LOCATION '{db_path.as_uri()}'"
    )

    spark.sql("DROP TABLE IF EXISTS spark_db.departments")
    spark.sql("DROP TABLE IF EXISTS spark_db.employees")
    spark.sql("DROP TABLE IF EXISTS spark_db.employee_salaries")
    spark.sql("DROP TABLE IF EXISTS spark_db.sales_report")

    sales_report_dir = db_path / "sales_report"
    create_table_sql = (
        f"CREATE TABLE IF NOT EXISTS spark_db.sales_report ("
        f"Region STRING, Country STRING, ItemType STRING, SalesChannel STRING, "
        f"OrderPriority STRING, OrderDate STRING, OrderID BIGINT, ShipDate STRING, "
        f"UnitsSold INT, UnitPrice DOUBLE, UnitCost DOUBLE, TotalRevenue DOUBLE, "
        f"TotalCost DOUBLE, TotalProfit DOUBLE) USING PARQUET LOCATION '{sales_report_dir.as_uri()}'"
    )
    spark.sql(create_table_sql)

    sales_path = Path.cwd() / "data" / "sales_report.csv"
    sales_df = (
        spark.read
        .option("header", "true")
        .option("inferSchema", "true")
        .csv(str(sales_path))
        .withColumnRenamed("Item Type", "ItemType")
        .withColumnRenamed("Sales Channel", "SalesChannel")
        .withColumnRenamed("Order Priority", "OrderPriority")
        .withColumnRenamed("Order Date", "OrderDate")
        .withColumnRenamed("Ship Date", "ShipDate")
        .withColumnRenamed("Units Sold", "UnitsSold")
        .withColumnRenamed("Unit Price", "UnitPrice")
        .withColumnRenamed("Unit Cost", "UnitCost")
        .withColumnRenamed("Total Revenue", "TotalRevenue")
        .withColumnRenamed("Total Cost", "TotalCost")
        .withColumnRenamed("Total Profit", "TotalProfit")
    )

    sales_df.write.mode("overwrite").insertInto("spark_db.sales_report")

    print("Created database spark_db and sales_report table from CSV:")
    spark.sql("SHOW TABLES IN spark_db").show(truncate=False)
    spark.sql("SELECT COUNT(*) AS count FROM spark_db.sales_report").show()
    spark.sql("SELECT * FROM spark_db.sales_report LIMIT 10").show(truncate=False)


def main() -> None:
    spark = create_spark_session()
    try:
        create_database_and_tables(spark)
    finally:
        spark.stop()


if __name__ == "__main__":
    main()
