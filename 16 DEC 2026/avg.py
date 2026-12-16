import numpy as np
import matplotlib.pyplot as plt

students=np.array(["Charu","Bharat","Swara","Ashish","Rohan"])

marks=np.array([
    [78,76,78,98],
    [56,78,34,34],
    [23,67,45,34],
    [43,56,45,23],
    [89,67,87,90]
])

subjects=["Python","DSA","ADBMS","NT"]
print (marks)
print(subjects)

sub_avg=marks.mean(axis=0)

std_avg=marks.mean(axis=1)

print("AVG SUB",sub_avg)
print("AVG STD",std_avg)
