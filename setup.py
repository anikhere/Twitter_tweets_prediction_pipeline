from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="twitterPrediction",
    version="0.0.1",
    author="Taha_anik",
    author_email="tahaanik729@gmail.com",
    description="End-to-end NLP pipeline for Twitter sentiment prediction",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/twitter-prediction-pipeline",
    project_urls={
        "Bug Tracker": "https://github.com/yourusername/twitter-prediction-pipeline/issues",
    },
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.8",
)