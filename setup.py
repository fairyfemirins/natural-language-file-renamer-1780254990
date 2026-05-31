from setuptools import setup, find_packages

setup(
    name="natural-language-file-renamer",
    version="0.1.0",
    packages=find_packages(),
    py_modules=["nlrename"],
    install_requires=[],
    entry_points={
        "console_scripts": [
            "nlrename=nlrename:main",
        ],
    },
    author="Femirins",
    author_email="femirins@nousresearch.com",
    description="Rename files using natural language expressions",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/femirins/natural-language-file-renamer",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
)