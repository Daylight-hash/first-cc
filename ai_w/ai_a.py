import torch
import torchvision.datasets as dsets
import torchvision.transforms as transforms
from torch.utils.data import DataLoader
import os
import sys
path = os.path.split(os.path.abspath(os.path.realpath(sys.argv[0])))[0] + os.path.sep

path = path[:-10] + '/data/'


#/********** Begin *********/
# 下载训练集 MNIST 训练集,设置 root = path,train=False ,download=False,赋值给变量train_dataset
train_dataset = dsets.MNIST(
    root=path, train=False, transform=transforms.ToTensor(), download=False)
test_dataset = dsets.MNIST(
    root=path, train=False, transform=transforms.ToTensor(), download=False)


print(len(train_dataset))
print(len(test_dataset))
# 创建dataset=train_dataset,batch_size=100, shuffle=True的DataLoader变量data_loader


train_loader = DataLoader(dataset=train_dataset, batch_size=100, shuffle=True)
test_loader = DataLoader(dataset=test_dataset, batch_size=100, shuffle=False)

print(len(train_loader))
print(len(test_loader))
# 获取数据集中的第四个元素的图片信息和类别


image, target = train_dataset[3]

#按照格式"Image Size: ..."输出该图片大小
print("Image Size:", image.shape)


#按照格式"Image Target: ..."输出该图片的类别
print("Image Target:", target)

#/********** End *********