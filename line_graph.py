# Creating simple line graph 

import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[6,7,8,9,1]
plt.plot(x,y)
plt.show()


#line graph with some styling 

import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[6,7,8,9,1]
plt.plot(x,y,'r',linewidth=2,linestyle='dotted')
plt.show()

# Line graph using marker keyword

import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[6,7,8,9,1]
plt.plot(x,y,marker='*',markersize=15,markeredgecolor='red')
plt.show()

#Line graph with beautiful representation

import matplotlib.pyplot as plt

x=[1,2,3,4]
y=[1,4,9,16]

plt.plot(x,y,linewidth=2,marker='*',color='green')
plt.label("Student Data",fontsize=24)
plt.labelx("Value",fontsize=14)
plt.labely("Square of values",fontsize=14)
plt.grid(True)
plt.show()
plt.savefig("Squares.pdf")
