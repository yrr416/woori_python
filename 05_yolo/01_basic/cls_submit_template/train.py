from ultralytics import YOLO

if __name__ == "__main__":
    model = YOLO("yolo11n-cls.pt")

    model.train(
        data=r"C:\Users\Woori\Desktop\woori\05_yolo\01_basic\cls_submit_template",
        epochs=2,
        batch=16,
        imgsz=256,
        device=0,
        name="test_run",
      
        seed=0
    )