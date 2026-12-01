# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %run "./loader_factory"

# COMMAND ----------

class AbstractLoader:
  def __init__(self,TransformedDF):
    self.TransformedDF = TransformedDF
  def sink(self):
      pass
class AirPodsAfterIphoneLoader(AbstractLoader):
  def sink(self):
    get_sink_source(
    sink_type="dbfs",
    df=self.TransformedDF,
    path="/Volumes/workspace/default/my_volume/output/airpodsAfterIphone",
    method="overwrite",
    params=None
).load_df()
class OnlyAirpodsAndIphoneLoader(AbstractLoader):
  def sink(self):
    params={
      "partitionByColumns": ["location"]
    }
    get_sink_source(
    sink_type="dbfs_with_partition",
    df=self.TransformedDF,
    path="/Volumes/workspace/default/my_volume/output/airpodsOnlyIphone",
    method="overwrite",
    params=params
).load_df()
    get_sink_source(
    sink_type="delta",
    df=self.TransformedDF,
    path="default.onlyAirPodsAndIphone",
    method="overwrite",
    params=None
).load_df()
    
class AvgTimeBuyingIphoneAndAirPodsLoader(AbstractLoader):
  def sink(self):
    params={
      "partitionByColumns": ["customer_id"]
    }
    get_sink_source(
    sink_type="dbfs_with_partition",
    df=self.TransformedDF,
    path="/Volumes/workspace/default/my_volume/output/avg_ttime_between_purchase",
    method="overwrite",
    params=params
).load_df()
    get_sink_source(
    sink_type="delta",
    df=self.TransformedDF,
    path="default.avg_ttime_between_purchase",
    method="overwrite",
    params=None
).load_df()

class Top3SellingProductsLoader(AbstractLoader):
  def sink(self):
    get_sink_source(
    sink_type="dbfs",
    df=self.TransformedDF,
    path="/Volumes/workspace/default/my_volume/output/top3_selling_products",
    method="overwrite",
    params=None
).load_df()