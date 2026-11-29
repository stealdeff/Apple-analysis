# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# DBTITLE 1,DataSink classes
class DataSink:
    # Абстрактный класс
    def __init__(self, df,path,method,params=None):
        self.path = path
        self.method = method
        self.params = params
        self.df = df
    def load_df(self):
         #Abstract method, Function will be defined in sub classes 
        raise ValueError("Not implemented")


class LoadToDBFS(DataSink):
    def load_df(self):
        self.df.write.mode(self.method).save(self.path)
class LoadToDBFSWithPartition(DataSink):
    def load_df(self):
        partitionByColumns = self.params.get("partitionByColumns")
        self.df.write.mode(self.method).option("overwriteSchema", "true").partitionBy(*partitionByColumns).save(self.path)
class LoadToDeltaTable(DataSink):
    def load_df(self):
        self.df.write.format("delta").mode(self.method).option("overwriteSchema", "true").saveAsTable(self.path)
def get_sink_source(sink_type,df, path, method, params):
    if sink_type =="dbfs":
       return LoadToDBFS(df, path, method, params=None)
    elif sink_type =="dbfs_with_partition":
       return LoadToDBFSWithPartition(df, path, method, params)
    elif sink_type =="delta":
       return LoadToDeltaTable(df, path, method,  params=None)
    else:
       return ValueError(f"Not implemented for sink type: {sink_type}")
 