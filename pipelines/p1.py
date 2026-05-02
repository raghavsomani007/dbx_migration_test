from prophecy_pipeline_sdk.graph import *
from prophecy_pipeline_sdk.properties import *
args = PipelineArgs(label = "p1", version = 1, auto_layout = False)

with Pipeline(args) as pipeline:
    table_1 = Process(
        name = "Table_1",
        properties = Dataset(table = Dataset.DBTSource(name = "s1", sourceType = "Seed"), writeOptions = {"writeMode" : "overwrite"}),
        input_ports = None
    )
    p1__countrecords_1 = Process(
        name = "p1__CountRecords_1",
        properties = ModelTransform(modelName = "p1__CountRecords_1"),
        input_ports = None
    )
    p1__datacleansing_1 = Process(
        name = "p1__DataCleansing_1",
        properties = ModelTransform(modelName = "p1__DataCleansing_1")
    )
    table_1 >> p1__datacleansing_1
