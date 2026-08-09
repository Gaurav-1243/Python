import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3' # Silences those TF info logs

import pandas as pd
import numpy as np
import sklearn
import torch
import tensorflow as tf

def verify():
    print("--- 100% Data Science Loadout ---")
    print(f"✅ Pandas: {pd.__version__}")
    print(f"✅ NumPy: {np.__version__}")
    print(f"✅ Scikit-learn: {sklearn.__version__}")
    print(f"✅ PyTorch: {torch.__version__}")
    print(f"✅ TensorFlow: {tf.__version__}")
    print("\n🚀 Status: You are fully equipped for any DS task!")

if __name__ == "__main__":
    verify()