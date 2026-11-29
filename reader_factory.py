# Databricks notebook source
class DataSource:
    # Абстрактный класс
    def __init__(self, path):
        self.path = path

    def get_df(self):
         #Abstract method, Function will be defined in sub classes 
        raise ValueError("Not implemented")


class CSVDataSource(DataSource):
    def get_df(self):
        return spark.read.csv(self.path, header=True, inferSchema=True)


class ParquetDataSource(DataSource):
    def get_df(self):
        return spark.read.parquet(self.path)



class DeltaDataSource(DataSource):
    def get_df(self):
        table_name=self.path
        return spark.read.table(table_name)   # таблица в UC — это и есть Delta


def get_data_source(data_type, file_path):
    if data_type == "csv":
        return CSVDataSource(file_path)
    elif data_type == "parquet":
        return ParquetDataSource(file_path)
    elif data_type == "delta":
        return DeltaDataSource(file_path)
    else:
        raise ValueError(f"Not implemented for data_type: {data_type}")



# COMMAND ----------

df_customer = get_data_source("csv", "/Volumes/workspace/default/my_volume/Customer_Updated.csv").get_df()
df_customer.show()
#когда я импортила csv данные  в databrics  , он превратил их сразу в таблицы, а все таблицы в Databricks физически лежат в формате Delta Lake .Т.е по логике мне этот класс и не нужен пока что
#update: я создала volume  - my_volume и туда файлы загрузила, и вот тут да уже применился класс абстрактный.
#P.S: второй вариант ниже это сразу таблицу читаем
df_transaction = get_data_source("delta", "workspace.default.transaction_updated").get_df()
df_transaction.show()

# COMMAND ----------

# DBTITLE 1,%run transform
# MAGIC %run "/Workspace/Users/tyrechr@gmail.com/Apple-analysis/transform"