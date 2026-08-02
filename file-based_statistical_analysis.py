import statistics as st

try:
    with open('inputdata.txt') as file:
       datalist=file.read().splitlines()
             xdata = []
       for i in datalist:   
           xdata.append(float(i))
except Exception as error:
    print(error)
else:
    with open('outputdata.txt', 'w') as file_2:
        mean_value = round(st.mean(xdata),3)
        s = round(st.stdev(xdata),3)
        #line1='Mέσος Όρος = '+str(mean_value)+'\n'
        #line2='Τυπική Απόκλιση = '+str(s) 
        file_2.write(f" Mean Value = {mean_value:.3f}\n")
        file_2.write(f"(Standard Deviation = {s:.3f}")
