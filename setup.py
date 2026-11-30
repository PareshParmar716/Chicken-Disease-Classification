
from pathlib import Path
from setuptools import setup, find_packages

# Read README file
this_directory = Path(__file__).parent

long_description = (
    this_directory / "README.md"
).read_text(encoding="utf-16")

# Project information
__version__ = "0.1.0"

REPO_NAME = "Chicken-Disease-Classification"
AUTHOR_USER_NAME = "PareshParmar716"
AUTHOR_EMAIL = "pp6003271@gmail.com"

setup(
    name="cnnClassifier",
    version=__version__,
    author=AUTHOR_USER_NAME,
    author_email=AUTHOR_EMAIL,
    description="Chicken Disease Classification using CNN and Deep Learning",
    long_description=long_description,
    long_description_content_type="text/markdown",

    url=f"https://github.com/PareshParmar716/Chicken-Disease-Classification",

    project_urls={
        "Bug Tracker": (
            f"https://github.com/PareshParmar716/Chicken-Disease-Classification/issues"
        ),
    },

    package_dir={"": "src"},
    packages=find_packages(where="src"),

    python_requires=">=3.9",
)
