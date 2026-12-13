from pathlib import Path
import tarfile
import urllib.request

DATASET_URL = "https://github.com/ageron/data/raw/main/housing.tgz"

DATA_DIR = Path("datasets")
TARBALL_PATH = DATA_DIR / "housing.tgz"
EXTRACTED_DIR = DATA_DIR / "housing"


def download_dataset(
    url: str = DATASET_URL,
    destination: Path = TARBALL_PATH,
) -> Path:
    """
    Download and extract the dataset from the given URL.

    Args:
        url (str): The URL to download the dataset from.
        destination (Path): The path to save the downloaded tarball.

    Returns:
        Path: Path to downloaded tarball.
    """

    # Create the destination directory if it doesn't exist
    destination.parent.mkdir(parents=True, exist_ok=True)

    if not destination.exists():
        print(f"Downloading dataset from {url}...")
        urllib.request.urlretrieve(url, destination)
        print(f"Dataset downloaded to {destination}.")

    return destination

def extract_dataset(
    tarball_path: Path = TARBALL_PATH,
    extract_to: Path = EXTRACTED_DIR,
) -> Path:
    """
    Extract the dataset from the downloaded tarball.

    Args:
        tarball_path (Path): The path to the downloaded tarball.
        extract_to (Path): The directory to extract the dataset to.

    Returns:
        Path: The path to the extracted dataset directory.
    """

    # Create the extraction directory if it doesn't exist
    extract_to.mkdir(parents=True, exist_ok=True)

    # Extract the tarball
    print(f"Extracting dataset to {extract_to}...")

    with tarfile.open(tarball_path) as tar:
        tar.extractall(path=extract_to)


    return extract_to


def ensure_dataset_exists():
    """
    Ensure that the dataset is downloaded and extracted.
    If not, download and extract it.

    Returns:
        Path: The path to the extracted dataset directory.
    """
    tarball_path = download_dataset()
    dataset_dir = extract_dataset(tarball_path)

    return dataset_dir

