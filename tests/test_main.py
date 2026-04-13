from pyspark.sql import SparkSession
from src.main import create_spark_session, run_wordcount_example


def test_create_spark_session():
    spark = create_spark_session("TestApp")
    try:
        assert spark is not None
        assert spark.sparkContext.appName == "TestApp"
    finally:
        spark.stop()
