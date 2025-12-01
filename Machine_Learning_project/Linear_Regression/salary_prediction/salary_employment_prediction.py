import pandas as pd
import numpy as np
from pandas import read_csv
import matplotlib.pyplot as plt
import seaborn as sns

data = read_csv('salary_employment.csv')


from ydata_profiling import ProfileReport
# salary_employee_report = ProfileReport(data, title="Salary Employment Report of Salary Employment", explorative=True)
# salary_employee_report.to_file('salary_employment_report.html')

### data preprocessing
data.describe()