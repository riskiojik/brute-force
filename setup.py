from setuptools import setup, find_packages

setup(
    name="brute_voucher",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "transformers",
        "torch",
        "numpy",
        "pyyaml",
        "requests",
        "beautifulsoup4"
    ],
    entry_points={
        "console_scripts": [
            "brute_voucher=vouchergen.main:main"
        ]
    }
)