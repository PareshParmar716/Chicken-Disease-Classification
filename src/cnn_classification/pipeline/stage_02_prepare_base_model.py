from cnn_classification.config.configuration import ConfigurationManager
from cnn_classification.components.prepare_base_model import prepareBaseModel
from cnn_classification import logger
from cnn_classification.pipeline.statege_01_data_ingestion import DataIngestionTraningPipeline





STAGE_NAME = "Prepare Base Model Stage"


class PrepareBaseModelPipeline:
    def __init__(self):
        pass

    def main(self):
        config = ConfigurationManager()
        prepare_base_model_config = config.get_prepare_base_model_config()
        prepare_base_model = prepareBaseModel(config=prepare_base_model_config)
        prepare_base_model.get_base_model()
        prepare_base_model.update_base_model()


if __name__ == "__main__":
    try:
        logger.info(f">>>>>>stage {STAGE_NAME}Stared<<<<<<<<<<<<<<<")
        obj = PrepareBaseModelPipeline()
        obj.main()
        logger.info(f">>>>>>>>> stage {STAGE_NAME} completed<<<<<<<<<<<<<<<<<<<<<<")
    except Exception as e:
        logger.exception(e)
        raise e         





        