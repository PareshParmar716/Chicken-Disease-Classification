import os 
from box.exceptions import BoxValueError
import yaml
from cnn_classification import logger
import json
import joblib 
from ensure import ensure_annotations

from box import ConfigBox 

from pathlib import Path
from typing  import Any 
import base64




@ensure_annotations
def read_yaml(path_to_yaml:Path) -> ConfigBox:
    """read yaml file returns
    
    Args:
    path_to_yaml(str):path like input

    Raises:
    valueError : if yaml file in empty 
    e : empty file 

    Retruns :
    ConfigBox : Configbox type
    
    
    
    """

    try: 
        with open(path_to_yaml) as yaml_file:
            content = yaml.safe_load(yaml_file)
            logger.info(f"yaml file : {path_to_yaml} loaded succesfully")
            return ConfigBox(content)
    except BoxValueError:
        raise ValueError("yaml file is empty")
    except Exception as e:
        raise e 




@ensure_annotations
def create_directories(
    path_to_directories: list,
    verbose=True
):
    """
    Create a list of directories.

    Args:
        path_to_directories (list):
            List of directory paths.

        verbose (bool):
            If True, display directory creation logs.
    """

    for path in path_to_directories:

        os.makedirs(path, exist_ok=True)

        if verbose:
            logger.info(f"Created directory at: {path}")



# Load JSON file
@ensure_annotations
def load_json(path: Path) -> ConfigBox:
    """
    Load JSON file and return ConfigBox.

    Args:
        path (Path):
            Path of JSON file.
    """

    with open(path, "r") as f:

        content = json.load(f)

    logger.info(f"JSON file loaded successfully: {path}")

    return ConfigBox(content)



# Save binary file
@ensure_annotations
def save_bin(data: Any, path: Path):
    """
    Save Python object as binary file.
    """

    import joblib

    joblib.dump(value=data, filename=path)

    logger.info(f"Binary file saved at: {path}")


# Load binary file
@ensure_annotations
def load_bin(path: Path) -> Any:
    """
    Load binary file.
    """

    import joblib

    data = joblib.load(path)

    logger.info(f"Binary file loaded from: {path}")

    return data


# Get file size
@ensure_annotations
def get_size(path: Path) -> str:
    """
    Get file size in KB.
    """

    size_in_kb = round(os.path.getsize(path) / 1024)

    return f"~ {size_in_kb} KB"


def decodeImage(imgstring,filename):
    imgdata = base64.b64decode(imgstring)
    with open(filename,"wb") as f:
        f.write(imgdata)
        f.close

def encodeImageIntoBase64(coroppedImagePath):
    with open(coroppedImagePath,"rb") as f:
        return base64.b64decode(f.read())