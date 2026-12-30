Getting to a server in localhost

A socket is just a door from an app into the kernel, one for each conversation. 
Eg. chrome's socket

HTTP request is made first by browser(just made)

Inside the kernel, two pieces of network code wrap the request.
1. TCP puts a small header in front with two port numbers, one the kernel pickedd for thr browser and 8000
2. Then IP puts its own header in frony of that with 2 addresses, from 127.0.0.1 to 127.0.0.1(we'll open both headers up later). They live in kernel, in software

Then the kernel reads the address and sees it's the same computer. So the wrapped request never go near the wifi chip. It goes through a loopback, a pretend network card made made of software and turns right around back up the stack.

On the back way up, the kernel takes both headers off and reads the port 8000.
Then it looks in its table of listening sockets to see which program asked for 8000. It's python... running backery.py
Now the bytes are inside backery.py

Then in same way HTTP resonse is sent. Down in teh kernel, around the loopback and up through the browser socket

#### Listening sockets
The kernel's table of determining who owns a port

address    :  port     state      program
127.0.0.1. :  8000     Listen   Python 97614


Last he browser builds the new page and it's GPU driver draws it and hte screens pixel change

Port 8000 isn't a hole. It's a number between 0 to 65535 in a table in kernel that says which program gets the data

A process normally can’t directly write into another process’s address space. With a pipe or socket, the sender makes a system call. The kernel typically copies the bytes from the sender’s user-space buffer into kernel-managed memory. Then, when the receiver reads, the kernel copies them into the receiver’s buffer. So, for those , it’s often effectively two copies. Shared memory is different