from setuptools import setup, find_packages
from io import open

setup(
    name="textstat-ttlab",
    packages=find_packages(
    include=["textstat_ttlab", "textstat_ttlab.*"]
    ),
    version="0.7.12.post2",
    description="textstat fork with German easy-word list",
    author="Shivam Bansal, Chaitanya Aggarwal",
    author_email="shivam5992@gmail.com",
    url="https://github.com/felixvoll/textstat",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    package_data={
    "textstat_ttlab": ["resources/*/easy_words.txt"]
    },
    include_package_data=True,
    install_requires=["pyphen", "nltk", "setuptools"],
    license="MIT",
    python_requires=">=3.6",
    classifiers=(
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3 :: Only",
        "Intended Audience :: Developers",
        "Intended Audience :: Education",
        "Intended Audience :: Science/Research",
        "Topic :: Text Processing",
    ),
)
