import os
print("calling fork....")
print("q")
res: int = os.fork()  
if res == 0:
    print("...In child process")
else:
    print("...In parent process")
# print("...Returned from fork")
# os.fork()   
# print("...Again Returned from fork")
