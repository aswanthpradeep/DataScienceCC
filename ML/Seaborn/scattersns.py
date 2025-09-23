import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

study_hours = [2, 4, 1, 6, 5, 7, 3]
exam_marks = [50, 70, 40, 85, 80, 95, 60]
plt.scatter(study_hours, exam_marks, color="red")
plt.title("Study Hours vs Exam Marks")
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.show()
