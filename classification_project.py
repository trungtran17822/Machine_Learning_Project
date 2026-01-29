import pandas
import pandas as pd
import sklearn.metrics
from fastjsonschema.ref_resolver import normalize
from matplotlib.pyplot import title
from pandas import read_csv
import ydata_profiling
from ydata_profiling import ProfileReport



data = read_csv('diabetes.csv')
# # sau khi doc du lieu, neu gia tri nao cang be thi mau se cang toi, con gia tri nao cang lon thi mau se cang sang


#sau khi chay profile xong va da co ban report thi command lai khong moi lan run no se lai tao ra 1 report khac nhau
profile = ProfileReport(data, title = 'Diabetes Report', explorative=True)
profile.to_file('diabetes Report.html')
#### Data statistic


x = data.drop("Outcome", axis=1 )
y = data["Outcome"]
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
#split data
x_train, x_test, y_train, y_test = train_test_split(x, y , test_size= 0.2, random_state=100991)
# data preprocessing
x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)

# tu tim hieu ve sklearn.svm va SVC
#pick up a model
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, confusion_matrix
model = RandomForestClassifier()

#train the selected model
model.fit(x_train, y_train)

#prediction
y_predict = model.predict_proba(x_test)
print(y_predict)

# for i, j in zip(y_predict, y_test.values):
#     # print("prediction:", i," ","actual outcome: ",j)
#     print("Predicted {}. Actual value {}".format(i, j))


# print("Accuracy: {}".format(accuracy_score(y_test, y_predict)))
# print("Precision: {}".format(precision_score(y_test, y_predict)))
# print("Recall: {}".format(recall_score(y_test, y_predict)))
# print("F1 Score: {}".format(f1_score(y_test, y_predict)))
# print("Confusion Matrix: {}".format(confusion_matrix(y_test, y_predict)))






