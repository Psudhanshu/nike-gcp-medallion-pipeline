import os
from pyspark.sql import SparkSession

def get_spark_session(app_name: str) -> SparkSession:
    """
    Creates a standardized SparkSession configured to talk to GCP BigQuery.
    """
    # 1. Point to your GCP credentials file
    # This automatically authenticates your local machine with Google Cloud!
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "/home/sud/projects/de_core/gcp_credentials.json"
    
    # 2. Build the Spark Session with the BigQuery connector package
    spark = SparkSession.builder \
        .appName(app_name) \
        .master("local[*]") \
        .config("spark.jars.packages", "com.google.cloud.spark:spark-3.5-bigquery:0.44.2") \
        .getOrCreate()
        
    # Set logging level to ERROR so our terminal doesn't get flooded with INFO logs
    spark.sparkContext.setLogLevel("ERROR")
    
    return spark