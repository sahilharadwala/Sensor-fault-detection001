from setuptools import setup,find_packages
from typing import List

def get_requirements(file_path:str)->List[str]:
    requirements=[]
    with open (file_path) as file_obj:
        requirements=file_obj.readlines()
        requirements=[req.replace("\n","") for req in requirements]
    return requirements


setup(
    name="fault--detect",
    version="1.1",
    author="sahil shah",
    author_email="sahilharadwala0@gmail.com",
    install_requirements=('requirement.txt'),
    packages=find_packages()
)