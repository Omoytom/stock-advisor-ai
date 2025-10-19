

from setuptools import setup, find_packages

setup(
    name="stock_advisor_ai",
    version="0.1.0",
    packages=find_packages(exclude=("tests", "docs")),
    install_requires=[
        fastapi, uvicorn[standard], pandas, numpy, scikit-learn, mlflow, docker
    ],
    include_package_data=True,
)



