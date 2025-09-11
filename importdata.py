from torchvision.datasets import FashionMNIST
from torchvision import transforms
import torch.utils.data as data
train_data = FashionMNIST(root="./data",train= True, transform=transforms.Compose([transforms.Resize(size=224),transforms.ToTensor()]),
            download=True)