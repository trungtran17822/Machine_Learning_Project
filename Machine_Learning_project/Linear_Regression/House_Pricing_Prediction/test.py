import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('housing.csv')

from ydata_profiling import ProfileReport
report = ProfileReport(data, title = 'Housing Report', explorative = True)
report.to_file('Housing Report.html')

