import torch
import torchvision.transforms as transforms
import timm
from PIL import Image

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

model = timm.create_model('resnet34', pretrained=True, num_classes=0)
model = model.to(device)
model.eval()

def extract_embedding(image_path):
    """
    Processes an image path and extracts its 512-dimensional feature tensor.
    """
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])
    
    img = Image.open(image_path).convert('RGB')
    tensor = transform(img).unsqueeze(0).to(device)
    
    with torch.no_grad():
        embedding = model(tensor)
        
    return embedding  # Returns the 1x512 feature vector map