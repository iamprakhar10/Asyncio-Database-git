import os
print("calling fork....")
os.fork()   
print("...Returned from fork")
os.fork()   
print("...Again Returned from fork")