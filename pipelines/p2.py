from prophecy_pipeline_sdk.graph import *
from prophecy_pipeline_sdk.properties import *
args = PipelineArgs(label = "p2", version = 1, auto_layout = False)

with Pipeline(args) as pipeline:
    script_1 = Process(
        name = "Script_1",
        properties = Script(
          ports = None,
          scriptMethodHeader = "def Script(spark: SparkSession, in0: DataFrame) -> DataFrame:",
          scriptMethodFooter = "return out0",
          script = ""
        )
    )
    p2__datacleansing_1 = Process(
        name = "p2__DataCleansing_1",
        properties = ModelTransform(modelName = "p2__DataCleansing_1")
    )
    s1 = Process(
        name = "s1",
        properties = Dataset(writeOptions = {"writeMode" : "overwrite"}, table = Dataset.DBTSource(name = "s1", sourceType = "Seed")),
        input_ports = None
    )
    s1 >> p2__datacleansing_1
    p2__datacleansing_1 >> script_1
