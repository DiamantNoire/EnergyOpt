from setuptools import find_packages, setup

setup(
    name="energyopt",
    version="0.1.0",
    description="MVP de pricing et décision pour le marché de l’énergie basé sur ENTSO-E",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "fastapi>=0.111.1",
        "uvicorn[standard]>=0.23.0",
        "pandas>=2.2.3",
        "numpy>=1.26.4",
        "scipy>=1.11.4",
        "statsmodels>=0.14.0",
        "pydantic>=2.9.0",
        "requests>=2.32.0",
    ],
    entry_points={
        "console_scripts": [
            "energyopt=energyopt.main:run",
        ],
    },
)
