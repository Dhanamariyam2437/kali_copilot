from setuptools import setup, find_packages

setup(
    name="kali-copilot",
    version="1.0.0",
    description="AI Copilot for Kali Linux — Powered by Claude",
    author="Your Name",
    python_requires=">=3.8",
    py_modules=["kali_copilot"],
    install_requires=[
        "anthropic>=0.25.0",
        "rich>=13.0.0",
    ],
    entry_points={
        "console_scripts": [
            "kali-copilot=kali_copilot:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: POSIX :: Linux",
        "Environment :: Console",
        "Topic :: Security",
    ],
)
