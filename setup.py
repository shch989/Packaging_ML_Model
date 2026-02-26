import io
import os
from pathlib import Path

from setuptools import find_packages, setup

# Metadata of package
NAME = "prediction_model"
DESCRIPTION = "Loan Prediction Model"
URL = "https://github.com/shch989"
EMAIL = "thch989@naver.com"
AUTHOR = "Seong Hyun JO"
REQUIRES_PYTHON = ">=3.10.0"

pwd = os.path.abspath(os.path.dirname(__file__))


def _read_text_file(path: str, encodings=("utf-8", "utf-8-sig", "utf-16")) -> str:
    """Read a text file with encoding fallbacks."""
    last_err = None
    for enc in encodings:
        try:
            with io.open(path, encoding=enc) as f:
                return f.read()
        except UnicodeDecodeError as e:
            last_err = e
            continue
        except FileNotFoundError:
            raise
    # If the file exists but none of the encodings worked
    if last_err:
        raise last_err
    raise UnicodeDecodeError("unknown", b"", 0, 1, "Cannot decode file")


# Get the list of packages to be installed
def list_reqs(fname="requirements.txt"):
    path = os.path.join(pwd, fname)
    try:
        content = _read_text_file(path)
    except FileNotFoundError:
        return []

    lines = []
    for line in content.splitlines():
        line = line.strip()
        # 빈 줄/주석 제거
        if not line or line.startswith("#"):
            continue
        lines.append(line)
    return lines


# Long description (README.md). Ensure it's always defined.
long_description = DESCRIPTION
readme_path = os.path.join(pwd, "README.md")
try:
    long_description = "\n" + _read_text_file(readme_path)
except FileNotFoundError:
    pass
except UnicodeDecodeError:
    # README 인코딩이 특이해도 빌드는 되도록 fallback 유지
    pass


# Load version from prediction_model/VERSION
ROOT_DIR = Path(__file__).resolve().parent
PACKAGE_DIR = ROOT_DIR / NAME

version_file = PACKAGE_DIR / "VERSION"
if not version_file.exists():
    raise FileNotFoundError(f"VERSION file not found: {version_file}")

about = {}
with open(version_file, "r", encoding="utf-8", errors="ignore") as f:
    about["__version__"] = f.read().strip()


setup(
    name=NAME,
    version=about["__version__"],
    description=DESCRIPTION,
    long_description=long_description,
    long_description_content_type="text/markdown",
    author=AUTHOR,
    author_email=EMAIL,
    python_requires=REQUIRES_PYTHON,
    url=URL,
    packages=find_packages(exclude=("tests",)),
    # VERSION 파일을 wheel에도 포함시키려면 package_data/include_package_data 같이 유지
    package_data={NAME: ["VERSION"]},
    include_package_data=True,
    install_requires=list_reqs(),
    extras_require={},
    license="MIT",
    classifiers=[
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3 :: Only",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: Implementation :: CPython",
        "Programming Language :: Python :: Implementation :: PyPy",
        "Operating System :: OS Independent",
    ],
)