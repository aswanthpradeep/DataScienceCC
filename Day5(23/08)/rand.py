import numpy as np
import numpy.random as random
# a = np.random.rand()
# print(a)
# b = np.random.rand(5)
# print(b)
# c = np.random.rand(2,3)
# print(c)

def optGeneration():
  print("OTP")
  otp = np.random.randint(0,9,size=6)
  print(otp)
optGeneration()