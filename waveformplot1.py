import scipy.io
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal as sg

# Full path to your .mat file
file_path = "/Users/prathumarikeri/Downloads/RTX/waveforms1.mat"

# Load .mat data
data = scipy.io.loadmat(file_path)

# Print keys to see all available variables
print("Variables in .mat file:")
print(data.keys())

# Loop through and show each variable’s shape/type
for key in data.keys():
    if not key.startswith("__"):  # skip MATLAB metadata
        print(f"{key}: {type(data[key])}, shape = {np.shape(data[key])}")
