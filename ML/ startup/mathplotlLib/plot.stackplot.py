import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
days=[1,2,3,4,5]
sleeping=[7,8,6,11,2]
eating=[3,7,5,4,7]
working=[2,6,7,3,8]
playing=[3,7,5,4,6]
plt.stackplot(days,sleeping,eating,working,playing,labels=['sleep','eat','work','play'])
plt.legend(loc='upper left')
plt.title("STACKED AREA PLOT")
plt.show()