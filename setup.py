"""
msutils - MindSpore 开发必备工具箱
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="msutils",
    version="1.0.0",
    author="whitea133",
    author_email="1309848726@qq.com",
    description="MindSpore 开发必备工具箱 - 让 MindSpore 开发更简单、更高效",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/whitea133/msutils",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.7",
    install_requires=[
        "mindspore>=2.0.0",
        "numpy>=1.19.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "black>=21.0",
            "flake8>=3.9",
        ],
        "vis": [
            "matplotlib>=3.3.0",
            "seaborn>=0.11.0",
        ],
        "cv": [
            "opencv-python>=4.5.0",
            "scikit-image>=0.18.0",
        ],
    },
    keywords=[
        "mindspore",
        "deep-learning",
        "machine-learning",
        "neural-network",
        "artificial-intelligence",
        "data-augmentation",
        "computer-vision",
        "nlp",
    ],
    project_urls={
        "Bug Reports": "https://github.com/whitea133/msutils/issues",
        "Source": "https://github.com/whitea133/msutils",
        "Documentation": "https://github.com/whitea133/msutils#readme",
    },
)
