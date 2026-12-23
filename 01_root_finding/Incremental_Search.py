## solving quadratic equation by incremental search method

import numpy as np

def f(x):
    return  1/np.sqrt(x) + 2*np.log10((0.002/3.7)+ 2.51/(1000*np.sqrt(x)))

for x0 in np.arange(0.005, 0.1, 0.005):
    x1=x0+0.005
    if f(x0)*f(x1)<0:
        print("root lies between (", x0 ,",", x1, ")")
    

    
    

