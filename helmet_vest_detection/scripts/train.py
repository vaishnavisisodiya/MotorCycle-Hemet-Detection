from ultralytics import YOLO

# Train YOLOv8 model on your dataset
def train():
    model = YOLO('yolov8n.pt')  # or yolov8s.pt for better accuracy
    model.train(data='data/data.yaml', epochs=20)

if __name__ == '__main__':
    train()
