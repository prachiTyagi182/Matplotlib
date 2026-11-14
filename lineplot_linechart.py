# import matplotlib.pyplot as plt
# x=[10,20,30,40,100]
# y=[100,200,300,450,140]
# plt.plot(x,y,color="blue",marker="o",linestyle="--",linewidth=3,label="2026 sales data")
# plt.xlabel("days------->")
# plt.ylabel("sales------->")
# plt.title("2026 sales data")
# plt.legend(loc="upper left",fontsize=12)
# plt.grid(color="gray",linewidth=1,linestyle=":")
# plt.show()

import matplotlib.pyplot as plt
import pandas as pd
data={
"salary":[
    10000,20000,33000,45000,67000]
}
df=pd.DataFrame(data)
df.loc[20]=0
# plt.plot(df["salary"],marker="o",color="red")
plt.boxplot(df["salary"])
plt.grid()
plt.show()