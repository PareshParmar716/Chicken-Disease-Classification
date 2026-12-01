from  cnn_classification import logger  
from cnn_classification.pipeline.statege_01_data_ingestion import DataIngestionTraningPipeline
from cnn_classification.pipeline.stage_02_prepare_base_model import PrepareBaseModelPipeline





STAGE_NAME = "Data ingestion stage"

try:
    logger.info(f">>>>>>stage {STAGE_NAME}Stared<<<<<<<<<<<<<<<")
    obj = DataIngestionTraningPipeline()
    obj.main()
    logger.info(f">>>>>>>>> stage {STAGE_NAME} completed<<<<<<<<<<<<<<<<<<<<<<")

except Exception as e:
    logger.exception(e)
    raise e  




STAGE_NAME = "Prepare Base Model Stage"



try:
    logger.info(f">>>>>>stage {STAGE_NAME}Stared<<<<<<<<<<<<<<<")
    obj = PrepareBaseModelPipeline()
    obj.main()
    logger.info(f">>>>>>>>> stage {STAGE_NAME} completed<<<<<<<<<<<<<<<<<<<<<<")

except Exception as e:
    logger.exception(e)
    raise e  