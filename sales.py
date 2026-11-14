import matplotlib.pyplot as plt
x=["mon","tue","wed","thur","fri","sat"]
y=[10,15,4,24,12,45]
plt.title("Bakery sales of this weekend")
plt.xlabel("days")
plt.ylabel("number of sales")
plt.plot(x,y)
plt.show()