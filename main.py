from  cnn_classification import logger  
from cnn_classification.pipeline.statege_01_data_ingestion import DataIngestionTraningPipeline




STAGE_NAME = "Data ingestion stage"

try:
    logger.info(f">>>>>>stage {STAGE_NAME}Stared<<<<<<<<<<<<<<<")
    obj = DataIngestionTraningPipeline()
    obj.main()
    logger.info(f">>>>>>>>> stage {STAGE_NAME} completed<<<<<<<<<<<<<<<<<<<<<<")

except Exception as e:
    logger.exception(e)
    raise e  