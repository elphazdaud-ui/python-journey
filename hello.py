# import datetime calls for function which enables coder to get day,month,year and time when he or she wants.

import datetime
#name is a variable which keeps name in it.
name="Elphaz Thomas"
# print() prints the input provided in it via terminal.
print(f"my name is {name} ! \n A Coder or python Dev \n Software Engineer to be but also \nData Engineer and the progress starts\n {datetime.date.today()} \n{datetime.datetime.now().strftime("%A/%d/%m/%Y, %H:%M:%S")}, which is Today!")
'''
print(f"my name is {name} ! \n A Coder or python Dev \n Software Engineer to be but also \nData Engineer and the progress starts\n {datetime.date.today()} {datetime.datetime.date.now().strftime("%A/%d/%m/%Y")}, which is Today!")
'''