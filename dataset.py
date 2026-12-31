
from torch.utils.data import Dataset as TorchDataset
import numpy as np
from PIL import Image
from torch.utils.data import Dataset, DataLoader

class DatasetWrapper(TorchDataset):
    def __init__(self, dataset, transform=None):
        self.dataset = dataset
        self.transform = transform

    def __len__(self):
        return len(self.dataset)

    def __getitem__(self, idx):
        x, y = self.dataset[idx]
        if isinstance(x, Image.Image):
            x = x.convert("RGB")

        # albumentations -> transform(image) -> {"image": ~~} 형태이므로 self.transform(image=np.array(x))["Image"] 와 같이 꺼내옴
        if self.transform:
            x = self.transform(image=np.array(x))["image"]

        return x, y
    