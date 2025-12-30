#From comp phys page 120
import matplotlib.pyplot as plt
import numpy as np

r=np.linspace(1.0,4.0,301)

def get_final_state(r_val,x0=0.5):
    for i in range(1,1000):
        x1=r_val*x0*(1-x0)
        x0=x1

    y=np.zeros(1000)
    y[0]=x0
    for i in range(1,1000):
        y[i]=r_val*y[i-1]*(1-y[i-1])
    return y

final_state_list=[get_final_state(r_val) for r_val in r ]
final_state=np.asarray(final_state_list)

plt.plot(r,final_state,'ko',markersize=0.5)
plt.show()