# Day 19 lightweight test demo

From the repository root, run:

```powershell
python demo_day19/run_demo.py
```

The demo loads actual pure-data helper functions from `lab_day19_student.ipynb` and checks them with tiny synthetic examples. It does not download VisDrone, install Ultralytics, train a detector, or require CUDA.

Image helpers `do_sang` and `dhash` are skipped because OpenCV (`cv2`) is not installed here. The demo does not validate training metrics or generate the final submission JSON files; use Colab/Kaggle with GPU for a full run.
