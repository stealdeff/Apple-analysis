# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# DBTITLE 1,Extractor
class Extractor:
  #Abstract class
  def __init__(self):
    pass
  def extract(self):
      pass
class PipelinesExtractor:
  def extract(self):
    #Implement the steps for extracting of reading the data
      transactionInputDF=get_data_source(
            data_type="csv",
            file_path="/Volumes/workspace/default/my_volume/Transaction_Updated.csv"
            ).get_df()
      transactionInputDF.orderBy("customer_id","transaction_date").show()
      customerInputDF=get_data_source(
            data_type="delta",
            file_path="workspace.default.customer_updated"
           ).get_df()
      productsInputDF=get_data_source(
            data_type="csv",
            file_path="/Volumes/workspace/default/my_volume/Products_Updated.csv"
            ).get_df()
      productsInputDF.show()
      inputDfs = {
        "transactionInputDF": transactionInputDF,
         "customerInputDF": customerInputDF,
         "productsInputDF": productsInputDF
        }
      return inputDfs