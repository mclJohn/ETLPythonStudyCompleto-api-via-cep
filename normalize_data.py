import os
import pandas as pd

input_dir = '01-bronze-raw'
out_dir = '02-silver-validated'

os.makedirs(output_dir, exist_ok = True)

for file in os.listdir(input_dir):
    input_path = os.path.join(input_dir, file)
     