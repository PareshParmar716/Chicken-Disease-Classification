from cnn_classification.config.configuration import ConfigurationManager
from cnn_classification.components.data_ingestion import DataIngestion
from cnn_classification import logger


STAGE_NAME = "Data ingestion stage"

class DataIngestionTraningPipeline:
    def __init__(self):
        pass

    def main(self):
        config = ConfigurationManager()
        data_ingeation_config = config.get_data_ingestion_config()
        data_ingeation = DataIngestion(config=data_ingeation_config)
        data_ingeation.download_file()
        data_ingeation.extract_zip_file()


if __name__ == "__main__":
    try:
        logger.info(f">>>>>>stage {STAGE_NAME}Stared<<<<<<<<<<<<<<<")
        obj = DataIngestionTraningPipeline()
        obj.main()
        logger.info(f">>>>>>>>> stage {STAGE_NAME} completed<<<<<<<<<<<<<<<<<<<<<<")
    except Exception as e:
        logger.exception(e)
        raise e         
