#creating simple bar graph

import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[6,7,8,9,1]
plt.bar(x,y)
plt.show()


#With some styling 

import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[6,7,8,9,1]
plt.bar(x,y,color='g')
plt.show()

#with different width

import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[6,7,8,9,1]
plt.bar(x,y,width=0.5,color='g')
plt.show()

#different bar colors and different width of the bar line

import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[6,7,8,9,1]
plt.bar(x,y,width=(0.5,0.6,0.4,0.5,0.8),color=('g','b','m','c','r'))
plt.show()
