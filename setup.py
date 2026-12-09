from pathlib import Path
from typing import List

from setuptools import find_packages, setup


def get_requirements(file_path: str) -> List[str]:
    """Return the package requirements from a file."""
    requirements = []
    with open(file_path) as file_obj:
        requirements = [req.strip() for req in file_obj.readlines()]

    return [req for req in requirements if req and req not in ("-e.", "-e .")]


requirements_file = Path(__file__).resolve().parent / "requirements.txt"
setup(
    name="mlproject",
    version="0.0.1",
    author="aravind",
    author_email="chagantiaravindkumar@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements(requirements_file)
)