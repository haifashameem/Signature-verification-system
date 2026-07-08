import torch

print("Is PyTorch working?", torch.__version__)
print("Can PyTorch see an NVIDIA GPU + CUDA?", torch.cuda.is_available())

if torch.cuda.is_available():
    print("Your exact Graphics Card is:", torch.cuda.get_device_name(0))
else:
    print("No NVIDIA GPU detected. PyTorch will use your CPU instead.")