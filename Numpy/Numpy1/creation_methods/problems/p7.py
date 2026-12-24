#create arr of even frm 2-50

import numpy as np

arr = np.arange(1,51) 

even_arr = arr[arr%2==0]
print(even_arr)

