import os

import torch
from torch.utils.data import Dataset
from torchvision import transforms
from PIL import Image
import numpy as np


class CycleGANDataset(Dataset):
    def __init__(self, data_dir, transform=None):
        self.data_dir = data_dir
        self.transform = transform
        self.imgs = sorted([
            name for name in os.listdir(self.data_dir)
            if os.path.isfile(os.path.join(self.data_dir, name))
            and name.lower().endswith(
                (".jpg", ".jpeg", ".png", ".bmp", ".webp")
            )
        ])

    def __len__(self):
        return len(self.imgs)

    def __getitem__(self, index):
        img_path = os.path.join(self.data_dir, self.data_dir[index])

        with Image.open(img_path) as image:
            img = image.convert('RGB')
        
        if self.transform is not None:
            img = self.transform(img)

        img = np.array(img)
        return img
