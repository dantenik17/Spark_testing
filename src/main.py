from pyspark.sql import SparkSession


def create_spark_session(app_name: str = "PySparkApp") -> SparkSession:
    return SparkSession.builder.master("local[*]").appName(app_name).getOrCreate()


def run_wordcount_example(spark: SparkSession) -> None:
    lines = spark.sparkContext.parallelize([
        "hello world",
        "hello pyspark",
        "hello spark",
    ])

    word_counts = (
        lines.flatMap(lambda line: line.split())
        .map(lambda word: (word, 1))
        .reduceByKey(lambda a, b: a + b)
    )

    for word, count in sorted(word_counts.collect(), key=lambda item: item[0]):
        print(f"{word}: {count}")


def main() -> None:
    spark = create_spark_session()
    try:
        run_wordcount_example(spark)
    finally:
        spark.stop()


if __name__ == "__main__":
    main()
