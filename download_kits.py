from kits23.download import download_case
from tqdm import tqdm
with tqdm() as pbar:
    download_case(0, pbar)

