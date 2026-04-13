from pathlib import Path

from pyspark.sql import SparkSession


def create_spark_session(app_name: str = "PySparkApp") -> SparkSession:
    warehouse_dir = str(Path.cwd() / "hdfs_warehouse")
    return (
        SparkSession.builder.master("local[*]")
        .appName(app_name)
        .config("spark.sql.warehouse.dir", warehouse_dir)
        .enableHiveSupport()
        .getOrCreate()
    )


def run_region_sales_by_region(spark: SparkSession) -> None:
    query = """
        SELECT Region, SUM(TotalRevenue) AS TotalSales
        FROM spark_db.sales_report
        GROUP BY Region
        ORDER BY TotalSales DESC
    """

    result = spark.sql(query)
    print("Total sales by region:")
    result.show(truncate=False)


def main() -> None:
    spark = create_spark_session()
    try:
        run_region_sales_by_region(spark)
    finally:
        spark.stop()


if __name__ == "__main__":
    main()
