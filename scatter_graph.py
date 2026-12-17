import matplotlib.pyplot as plt

x=[1,2,4,3,5]
y=[5,4,3,2,1]

plt.scatter(x,y)
plt.show()

# PyLab 
from numpy import *
from pylab import *

x=linspace(-3,3,6)
y=x**2
plot(x,y)
show()
