# File system
A file system is a method that a computing system is using in order to manage, store and access files.
The file system handles everything right from naming the file to deciding it's logical data structure

Basically it allowws us to control the data which is stored on our drives or whatever the storage we use.

In most cases file system allows us to manipulate these files in the way we want as long as it is supported by the file system. Eg. -> Copying, moving, renaming, deleting etc...

There are many different types of file systems.
Most different operating systems support different variety of file systems

Think of the index for all data which is stored on a storage device

### HOw do file ststems work?
The file structure defines the naming structure and rules to name different files.
Some file systems are case sensitive in nature
It also defines the character length of a file, while naming the file we can't go beyond a specific character limit otherwise the file system automatically triggers an error message

Apart from the basic information, the file system also holds advance detaijls such as size of the file, it's attributes and it's target location. All this data is stored as metadata whih is a separate block on the storage devices our system uses to fetch data

This metadata also stores the directory arrow key to pinpoint the exact location of a particular file on the storage device


>>> zsh --version
zsh 5.9 (arm64-apple-darwin24.0)
>>> /bin/../usr/../bin/./zsh --version 
zsh 5.9 (arm64-apple-darwin24.0)

Both give same results.
*It means paths are routes, not addresses*

We can understand it as a walk. A walk has to begin somewhere(not necessarily root)

A directory is also a file whose content is a table, and each row in that table maps a name(other files/directories in that directory) toa number

"/" and "0" can't be used to name the files
One is used as a sperator and other as the indication where the file name ends

File extensions also work in the same way. the ".txt" contains "." which is just another character in the file's name. ".txt" means nothing to the system at all

All files are bytes, the only difference is just how those bytes are organized, and nothing anywhere enforces that a file's name matches its contents.

the table stores name with "inode"(a number).
An inode is a record which holds everything the system knows about a given file, for example - 
It's size,
file type
owner
permission
modified
link count
data: pointers to the actual file's content on the disc

These inodes are themselves stored somewhere(we'll call taht inode store). The exact shape of the inode store is decided by the file system implementation.

What's consistent is that whatever the structure is, it's indexable by number, and that index is inode number


A file doesn't know what it is named, it can't.
The name is not even the property of file to begin with. It's just a row in some directory that happens to reference it


The file's name. it's metadata, and it's content are all separable

THe kernel keeps the working directory for every process, right alongside things like process ID. A process's working directory is inherited from it's parent at birth, and changing it in the child does nothing whatsoever to the parent

>>> which cd
cd: shell built-in command

>>> which ls
/bin/ls


"cd" can't effectively run as as a child process of a shell. But all programs spawned from the shell run as child processes



# Process

A program file can sit on disk indefinitely without ever running. It contains instructions, but really these instructions are only a decription of what could happen. At some point the OS take those instructions and turns them into activity, into something that can make progress, interact with the outside world, and eventually come to an end. 

At ome point the OS turns those instructions into a process.

A program file doesn't contain enough information to fully describe the running instance of that program. 

And in general to fully describe a running program is to keep enough information such that we're able to pause it's execution, step away and do something else and then come back later and resume from exactly where we left off.(This requirement will become clear once we understand process scheduling)

Preserving this execution state allows the operating system toshare each CPU core among many different processes and threads, which allows the computer to juggle far more work than what otherwise be possible 

we have to preserve amny prgram's additional state
Every other register's value
Every in-memory variable
every in-progress function call

The OS solves this problem by introducing a structure called *process control block* or PCB

When you launch a program, the OS usually creates one process for it. That process may have one or multiple threads, but that’s different from multiple processes. The program—or its runtime—can ask the OS to create more processes, and the OS schedules all of them. But it doesn’t automatically split your code into processes.

the program counter is a CPU register holding the address used to fetch the next instruction for the thread currently running on that CPU. When the thread stops running, its value is saved with that thread’s state(in memory). Misconception: it is not one shared value of an entire process when that process has multiple threads; each thread has its own.

For a process, The OS can keep many more threads waiting, with each thread’s program-counter value saved in memory. When a thread gets a turn, the OS restores that saved value into the physical register. So thread counts are limited by memory and OS limits, not by the number of program-counter registers.



prakharsingh@Prakhars-MacBook-Pro-2 gitt % ps
  PID TTY           TIME CMD
10143 ttys000    0:00.17 -zsh
 3319 ttys001    0:00.27 /bin/zsh -il
 3347 ttys002    0:00.04 /bin/zsh -il
 3348 ttys003    0:00.05 /bin/zsh -il
40488 ttys003    0:00.08 uv run mlflow ui --backend-store-uri sqlite:///mlflow.db --port 5001
40489 ttys003    0:15.96 /Library/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Conte
40540 ttys003    3:04.05 /Library/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Conte

"ps" is command for process status(not program status)
It returns the snapshot of the processes that OS currently knows about

Each row of output from "ps" represents one process.
The "CMD" column of the output of "ps" command teslls us which program the process is running


"PID" uniquely identifies a process(not program) as long as it exists

Processes use virtual address to access the memory. Therefore two processes can use the same virtual address without referring to the same byte in RAM.
Note: Memory map is used to amp virtual address to exact bytes in RAM


*PROCESS IS RUNNING INSTANCE OF A PROGRAM THAT'S ENCAPSULATED BY A PCB(process control block), HAS A UNIQUE IDENTITY ON THE OPERATING SYSTEM AND IS GIVEN IT'S OWN INDEPENDENT VIEW OF MEMORY*

### How does a system turns a program file into a process?
The question phrasing is slightly misleading...

On unix, the system doesn't look at a program file and spawn a process to run it. Rather, a process is first spawned by an existing process, then the new process looks at that program file and decides to run it of it's own accord


>>> ps -eo pid,ppid,comm
  PID  PPID COMM
    1     0 /sbin/launchd
  309     1 /usr/libexec/logd
  311     1 /usr/libexec/UserEventAgent
  313     1 /System/Library/Frameworks/CoreServices.framework/Versions/A/F
  314     1 /System/Library/PrivateFrameworks/MediaRemote.framework/Suppor
  317     1 /usr/sbin/systemstats
  320     1 /usr/libexec/configd
  3522  3306 /bin/zsh
  2204 10136 login
  2206  2204 -zsh


This parent child relationship connects processes into a tree, and if we chase the parent of a process far enough, we will eventually reach the root of the tree

traditionally, unix calls this root process "init", and it has the process id of 1, and parent process id of 0. ON macOS it's called "launchd"

"init" wasn't created by any another user process, it was spawned by the kernel while the system was booting

Then it went on to spawn more processes, such as terminal application, which in turn spawned more processes, like shell and so on and so on

#### What needs to happen for an existing process to spawn another process.
The OS needs quiet a bit of information to amke that happen. 
It needs to know which program to run, 
which arguments and environment to give it, 
where it's working directory should be, 
what identity, permissions and other resourcesit should begin with


In UNIX's design, most new processes don't need every detail invented from scratch. They start inside an existing process tree, and very often much of
their initial state should resemble the state of their parent. 


A child proces generally inherits it's environment, it's working directory and it's permissions from the  
parent process.

So *UNIX starts by simply copying the parent process.*
That copy is frree to change whichever details it needs
to using ordinary operation that it already has available. Finally, once that process has been staged as desired, it can replace it's own program, the one that's currently running, with a different one.


*In other words we have divided the job of launching a program into two composable steps.*
1. Duplicate the current process - Fork
2. Replace the program of a running process


##### Fork
When a process calls fork, the OS begins constructing a new process with a new identity and a new PCB, but with an address space that initially presents the same as its parents

Once a child is running, something strange happens.
Since it's Program, memory and program counter were all copied from it's parent, it continues executing the same program from the same position as it's parent process

>>> glow fork.py
              
import os
print("calling fork....")
os.fork()   
print("...Returned from fork")
os.fork()   
print("...Again Returned from fork")    
  
>>> python3 fork.py
calling fork....
...Returned from fork
...Again Returned from fork
...Returned from fork
...Again Returned from fork
...Again Returned from fork
...Again Returned from fork

If both processes(from fork) resumes the same program from the same points and they see the same memory, how
can they possibly go on to do different things?

We need a way to differentiating the tow processes from within the program. Luckily fork can help us here

Since fork is called once but returns twice, we just need to make sure that it returns something different between the two processes.
- In parent process, fork returns the process ID of the enw child
- In the child process, fork return zero

##### exec
It erases the process's existing address space and constructs a new one from the requested program, and then resets it's CPU context so that the execution resumes from that new program's entry point.

*exec doesn't create a new process*
The process keeps the same ID and the same parent, but continues with an *Entirely new program image*
If exec succeeds, it will never return to the caller, the instructions that called exec are no longer reachable in the address space at all because they have been replace d by the instructions belonging to the new program








# How and Why does sudo work
Let's assume we ask the computr to do somethng, it refuses but why putting sudo on front changes it's mind?

Let's understang who the OS thinks we are, how it decides what we're allowed to do, and what sudo changes about that decision


>>> whoami
prakharsingh
>>> id -u
501

We shouldn't call  UID(user id) as "my" ID. After all prakhar is not really the one reaching into the file system and retrieving hte bytes. A program is doing it on my behalf(more precisely, a process is doing it)

Process is running instance of a program and the kernel keeps track of lots of information about each process, including which user it's running on behalf of


RUNNING AS USER501 *ISN'T SAME AS* RAN BY USER501

These are two different things. And it becomes clear why if we start tracing our shell processes's ancestory back through the process tree, doing this will eventually reach "init" process started by the kernel before we even logged in. Those processes can't have been started by us.

Somewhere in that chain though, a process had to assume our user's identity. Sometimes we want a child process to use a different identity for permission checks while the parent retains the priginal one. Check is obviously done by kernel

UNIX keeps track of these using a *real UID*, which typicallt identifies the userwho launched the program, and an *effective UID* which identifies teh user that the process is running as.

These two are very often the same but a process can infact retain it's "real UID"(rUID) while assuming a different eUID

>>> ps -o user -p$$ ====>(which user the shell process is running as)
USER
prakharsingh

The fact that eUID are actually tied to processes means Alice and Bod can run the same program using the exact same command and get different reults

It also means that a user doesn't necessarily represent a person, Some user accounts(eg. root) exist specifically for software to run under

Kernel knows now which user identity a process is running as.

But to keeps file private, we need something attached to each file to compare that user identity against. Here returns our previous topic===> *inode*

What if multiple users want access of a file, one approach could be to add permission to every user and specify it in inode for each file.

The smarter approach will be to form a *group*
*groups* is a named collection of users accounts.


drwxr-xr-x@  6 prakharsingh  staff      192 Dec 19 19:13 gitt

Just because you are a member of a file owning group doesn't mean that we are able to read that file. In fact even if we are the owner of the file, there's no guarantee tht we'll be able to read it. The reason comes down to file's permission.

ON UNIX each file has it's own permission associated wiht it taht tells us what various classes of users are allowed to do.
*WTF???*, Didn't we attached groups so that we wouldn't have to attach permisssions to each file independently for every user????

We are attaching a fixed sets of permission whose size doesn't depend on how many users need access. And that set turns out to be remakably small. 

It's incredible considering how many types of info we store in files, documents, music, photos, videos, programs etc. We don't make permission format for each of these

READ -- WRITE -- EXECUTE

-rw-r--r-- ==> owner | owning group | other

The kernel first checks whether the process is running as the owner, and if so, then it uses the owner permissions. Otherwise if one of the processes groups matches the files groups, it uses the groups permission, and if neither matches, it uses other.
IT always selects just one triplet, so permissions don't add together

FilE owner can change the permissions given to groups and others. Simply adding a group to a file doesn't give all the group access to that file 

Group identity and group permissions(tells us what users in that group are allowed to do) are different


Read, write and execute are not the only things we can do with a file. What about creating, moving and deleting these files
Disabling write permissions doesn't mean anything if a user can delete any file they wish.
All of these operations fit inside the 9-bit model. It's just that these operations are actually controlled by the 9 permission bits of the file's parent directory

In Unix-like systems, a directory is a special kind of file. Its job is to store directory entries: names that point to the inodes of files and subdirectories inside it. But it’s a special type—you work with it through directory operations like listing, creating, or removing entries, rather than treating it like ordinary text or video data.

Remember what a directory contains. 
A directory is a table that mapsnames to files or more precisely, itmaps names to inodes


A directory also has same 3 permission bits that we saw in regular file but we just need to interpret them in terms of what a directory does

(r) read -> list
(w) write -> create/destroy/move
(x) execute -> search(allow us to look up a name(which we already know) ni directory and then continue following the path from there)


Tis is why accessing a file requires more thhan permission on the file itself. The process also needs search permission on each directory that it traverses to reach it

So even a readable file can't be accessed if the path to it is blocked

Putting sudo before won't change the permissions of the file, it will change the identity of the process asking to read it
UNIX has a special user account called root with user ID 0. Processes running as root have privelages that ordinary processes don't, including the ability to bypass the usual file permission checks.
sudo ----> super user do

It allows an authorized user to run a command as another user. And by default, that other user is root. Not everybody is allowed to do this, sudo checks a policy specifying who's allowed to run which commands as which user, and it will ask us to authenticate with our own password

So the computer hasn't been persuaded to ignore an earlier decision. It's simply answering a different request from a process with a different identity





# How the shell works
The word terminal is a historical accident, it refers to the physical hardware terminals that people used to connect to mainframe computers

Modern terminals are just applications that emulate the behaviour of those ancient devices. 

A trminal emulator handles the visuals such as fonts, colors, and scrolling. *But it doesn't actually interpret any of our commands*. THat job belongs to a separate program running inside the terminal called shell.

The name *shell* comes from a role as sort of protective outermost layer of OPerating system. It sits on top of kernel, which is the core that actually manages our hardware, our running processes, and our files.

The shell accepts our text ax input and translates it into clean requests that the kernel can understand. And in this way, kernel never has to accept raw human text as input, only the shell does.


Shell is a program(executable file) that is somewhere on disk containg instruction that define how the shell behaves. Like any other program, shell also runs as a process. It has it's own process ID, it's memory and ability to spawn child processes

>>> echo $SHELL
/bin/zsh --> The shell program lives here

echo just prints it's arguments back to the screen

#### How did $SHELL became /bin/zsh
To understand that let's talk about environment variables

An environment variabe is a *text* variable(not a number, array or anyhting else) which a process saves it in it's *memory address*, not the PCB

an environment variable is a named string value in a process’s environment: a collection of key-value pairs provided when the process starts, usually inherited from its parent. Processes read them as configuration, like a search path or locale. A child gets its own inherited environment, so later changes don’t propagate back

Internally maintains a map from variable names to values called the environment. And the name SHELL is one of the entries in this map


>>> printenv
COMMAND_MODE=unix2003
HOME=/Users/prakharsingh
LOGNAME=prakharsingh
MallocNanoZone=0
SHELL=/bin/zsh
SSH_AUTH_SOCK=/private/tmp/com.apple.launchd.0k8km6WiYx/Listeners
TMPDIR=/var/folders/l2/cnwkl1f51dq2wwpmmcc84_h80000gn/T/
USER=prakharsingh

Most of these environment variables are set by the OS or our shell configuration

--->  $ sign is just an expansion operation which tells the shell to replace a variable's name wiht it's value(even without echo)

>>> NAME=ryan 
>>> % echo $NAME
ryan
>>> % printenv NAME

Why it didn't print our name? What's the differeence between the shell and the name that causes printenv shell to print the value associated with the shell variable, but the printenv name seems to print nothing

"printenv" don't print the entire environment. It only prints a subset of the whole environment map. *It's not really printenv's fault*
As the shell process maintains the internal map of variables, it also marks each entry as expoerted or not exported. The difference is that exported variables are exported to child processes.

When we typed *printenv* the shell process spawned a new child process *printenv* to run that program. Exported variables are the ones that get passed from the shell process down to the chiold process


People casually can call exported variable as Environment variable and an non-exported variable as shell variable. We can promote a shell variable to exported/environment variable using *export* keyword

>>> export NAME
>>> printenv NAME
ryan

##### Why would we want any shell variable not to be exported

Shell is a scripting language in it's own right. We are naming a variable like NAME...

The answer comes down to how we conceptualize what exactly an environment really is

We know it is a map, it stores text variables, and we knowtht it belongs to the shell process.

It's not some type of shared global state, it truly belongs only to the child process where it was created.

Should PPID be also inherited from the parent process?

Understand Environment as a snapshot and environment variable as just text


*which* command takes another command name as argument and returns the exact location where hte shell finds the corresponding program file. 

>>> which printenv
/usr/bin/printenv

This just tells us where it finds that program, not how it knew where to look

#### How does the shell take a name of program like "printenv" and turns it into a path, into an actual location on disk

One way is to map every command name to paths, just like shell variables
But the shell will have to store this for every single program name that we wanted to recognize

Another approach could be that the shell searches the entire machine from top to bottom every time we run a command looking for a program with a matching name. But that would be very slow and it doesn't know what to do if two programs have same name, let alone if here is a file with same name which is not an executable

We can fix this problem by picking one single directory, and declaring that all programs must live there. While this solution is closer tho the real implementations, it has some problems tht will cause real OS-level trouble

THTE REAL SOLUTION:
The shell keeps a short list of directories to search through, called the PATH, and it exposes that list as an environment variables, so we're able to modify it. Whenever shell process need to locate a program, it walks the directories on path one by one in order, and it tops at the first match

>>> echo $PATH
/Users/prakharsingh/Desktop/Asyncio_database_Git/.venv/bin:/opt/homebrew/bin:/opt/homebrew/sbin:/Library/PostgreSQL/17/bin:/Library/Frameworks/Python.framework/Versions/3.14/bin:/usr/local/bin:/System/Cryptexes/App/usr/bin:/usr/bin:/bin:/usr/sbin:/sbin:/var/run/com.apple.security.cryptexd/codex.system/bootstrap/usr/local/bin:/var/run/com.apple.security.cryptexd/codex.system/bootstrap/usr/bin:/var/run/com.apple.security.cryptexd/codex.system/bootstrap/usr/appleinternal/bin:/opt/homebrew/bin:/opt/homebrew/sbin:/Library/PostgreSQL/17/bin:/Library/Frameworks/Python.framework/Versions/3.14/bin:/Users/prakharsingh/.docker/bin:/Users/prakharsingh/.vscode/extensions/ms-python.debugpy-2026.6.0-darwin-arm64/bundled/scripts/noConfigScripts:/Users/prakharsingh/Library/Application Support/Code/User/globalStorage/github.copilot-chat/debugCommand:/Applications/Visual Studio Code.app/Contents/Resources/app/bin/copilot-shim:/Users/prakharsingh/.docker/bin

It's a single colon-separated string, rather than an array or list. Because all environment variables are only just text

https://www.youtube.com/watch?v=hV3_XZXeDQo&t=311s


So if we are ever ruunning into command not found errors, or we expect one program to run, but another program runs, the PATH is usually a good first place to check


# Why applications are OS specific?

We can use linux and windows on same machine, but that doesn't mean we can run windows programs on Linux even though both use the same CPU.

But why????

Applications are not only architecture specific, but they are also OS specific
Fundamentally, applications compiled on one OS can't be executed on another

Question: Why are applications Operating system specific?
Computer science Graduate: System calls

CPU operatees in 2 modes
1. User mode
2. Kernel Mode(Privilaged mode)

In kernel mode CPU can execute any instruction in it's instruction set granting it full control over the system. This includes the ability to manipulate IO devices and Hardware components like CPU timers or Memory management units

In user mode, CPU is restricted to a limited subset of instructions(move data, copy data, Arithmetic Operations, Floating point OPerations, Bitwise operations, Eval conditions, loops). In this mode CPU can't execute preivelaged instructions required to directly control hardwares.

User programs run in user mode, while Operating system operates in kernel mode. The OS makes sure that no user program can ever gain unauthorized access to kernel mode. This separation is crucial for security, but it introduces a problem, even for a simple program for sending a message, user programs need a way to access Hardware

Solution: User program can't manipula Hardware, it can request the OS to do it in it's place. *System calls* provide an interface to services offered by the OS

System calls are usually available as functions written in C or C++. THey can be braodly categorized in 6 major groups

1. Process control: CreateProcess/fork, ExitProcess/exit, WaitForSingleObject/wait
2. Flie Management: CreateFile/open, ReadFile/read, WriteFile/write
3. Device management: SetConsoleMode/ioctl, ReadConsole/read
4. Information maintainance
5. Communications
6. Protection

Each OS provides it's own set of system calls and this is where compatibilty issues begin to arise. In practice most program relies on system calls. And too much system calls are made.

So if other OS haven't implemented them in same way, tehn the program simply won't work. Their functionality can vary significantly.


The same Python code can run faster on one architecture than another. CPU design, clock speed, caches, and the interpreter build all matter. Native libraries matter too—for example, one may use that CPU’s vector instructions especially well. So portability doesn’t imply identical performance






# Size of variables matters
in scipting languages like python or Typescipt, we don't need to specify the size of the variable.

It's the interpreter's and not our responsibility to decide where and how much space in memory the variables require. Potentially, and almost always we'll end up using a lot more memory than necessary. 

Using 8 bytes to store ages is too much waste, especially if storing a lot of them in a collection like array

# Concurrency and parallelism

Concurrency is about dealing with lots of things at once, but parallelism is about doing lots of things at once

At begining computers were made for one user and one program at a time. The CPU sat idle for most of the times as significant amount of setup time was required to load a program. While tapes were being mounted or the programmer was typing commands, the CPU sat idle. 

But even though it was doing nothing, other programmers still couldn't use it because computer was designed to be use by one user at a time and one program.

Computers were expensive and owners wanted for their computer to be used as much as possible to get as much asa they could from their money. This is where early *Operating Systems* were born.

Researchers eventually concieve the notionos enabling multiple users to connect to a singlecomputer simultaneously, but with the OS arbitrating access to the hardware. Under this approach, each user accessed the computer through some type of I/O device such as teletype writer or dumb terminal.

This setup enabled computer to execute one user's program while thers were eitherloading theirs or awaiting user inputs.

But what if multiple users were ready to run their program simultaneously?
One approach could be to execute them one after the other sequentially. However even though the CPU will always be utilized here, users would have to wait for a long time to start seeing results from their programs

When PCs were introduced for home market, INSTEAD of using concurrency to allow multiple users to use same computer at the same time, it was used to allow a single user running multiple programs at the same time

Programs doesn't need to be literally split and mixed, instead they're loaded normally and the OS makes the CPU switch between them by changing the address register value.

### When is the OS itself getting executed?
The OS is also a software, it needs CPU to do it's job
when a program starts running it's labelled as a process, the OS employs a specific datatype to store the details of each running process. These processes are lined up in a queue which is overseen by a special part of the OS known as the scheduler.

When CPU becomes available, another component called the dispatchersteps in and reads the topmost element from the queue, reads the processinformation and configures the address register so that the CPU can accesss that process in memory(way more complicated)

When we write code, we don't write instructions to give the CPU back to the Operating system, or do we?

In practice user programs depend on OS to perform essential tasks. When we use functions to open a file, or requesting memory, we are interacting with the OS.

These interactions occur through interruptions at the hardware level. Interruptions acts as signals to the CPU, when these interruptions happen, the CPU pauses its current task, saves it's state by taking a snapshot in memory and immediately jumps to a predefined location in memory where hte interrupt service routine associated with that specific interruption resides, this routine is somewhere in the memory region allocated to the OS.

Programs use interruption extensively, especially for I/O operations. Now OS can not only handle the  given task, but also other tasks including scheduling processes

A system call and a hardware interrupt are related because both can transfer control into the kernel through a protected entry. But a system call is an intentional request by a program, usually via a special instruction. An interrupt is usually an asynchronous hardware event, like a device.


### What about infinite loop with no interruptions
The OS may never gain control if we only allow it to take control on interrupts. THis poses a security risk by malicios programs

There is no software fix for this issue, so harware intervention is necessary. To prevent any user program from completely taking over the CPU a Hardware timer is deployed. It's function is straightforward, a time limit is set and it begins counting down, once the timer expires, it triggers an interruption.

The timer is typically implemented in the CPU itself, so before allocating the CPU to any other process, the OS dispatcher uses a privelaged instruction to set and start the timer

If processes take too long to interrupt, the timer ensures that the OS WILL EVENTUALLY REGAIN CONTROL.




A user program and the kernel are both instructions in memory, but hardware privilege separates them. The kernel lives in protected RAM regions


User process can request the system calls the kernel exposes, not arbitrary kernel instructions. The CPU enters a fixed kernel entry point; the kernel reads the system-call number and arguments, checks permissions and validity, then accepts or rejects it.















# CPU Scheduling explained
Program is simply a file containing instructions and data. A process is one particular execution of a program's instructions together with the state and resources that belong to it. Fundamentally this distinction matters because the same program can be executing more than once.

Each execution will have it's own identity, it's own place in the instructions, and it's own values to work with.

THe kernel tracks such information in a structure called Process control block(PCB) 


the kernel configures a hardware timer that generatesan interrupt when it expires. And in response, the CPU transfers control back to thekernel. THe kernel scheduler can then allow the same process to continue, or decide that another process should have a turn. 

Taking the CPU away froma process that would otherwise continue so that another one can run is called preemption

The preempted process moves to the ready state, and the kernel will swap in the selected process, and ensure that a future timer interrupt will let it regain control from that new process. 

## How a Single Bit Inside Your Processor Shields Your Operating System's Integrity

User programs can't a

The one-bit register—called the mode bit—controls whether the CPU is running in privileged/kernel mode or restricted mode to enforce access to privileged instructions . When set to 1, the processor runs in privileged mode and can execute any instruction, whereas 0 puts it in restricted mode and blocks privileged instructions

How and who can flip the value of the mode bit. Switching mechanisms are implemented through interrupts


The OS can read or write anywhere in the physical memory, including the address space of user programs

Because memory layouts vary and jumping into user space on an interrupt would be dangerous, privileged instructions let the operating system set the exact jump address for interrupt handlers

The OS also uses privileged instructions to configure the memory management unit (MMU) so user processes cannot overwrite interrupt handler locations and hijack the systems


We don’t call the kernel a process. It runs in privileged mode, often while handling work for a process that made a system call. Its separate services, though, like background daemons, are often ordinary processes. The CPU executes kernel instructions in privileged mode. Those instructions manage processes, memory, devices, and files— and handle events like system calls and interrupts. So it’s running code, but not usually packaged as its own process.





# IPC(Inter Process Communication)
Cooperating processes reqires a mechanism for Inter-Process Communication that enables them to exchange data, sending and receiving information between each other.

There are two fundamental models to do this communication
1. Shared memory
2. Message passing

## Shared memory
Shared memory allows processes to share a memory space. Through privelaged instructions, the OS enforces isolation preventing processes from accessing each other's memory. If a process tries to read/access other process's memory, it will cause an interrupt and OS terminate that process enforcing the isolation

To overcome this, the OS requires the two processes to agree to remove this restriction. Typically a shared memory region is created using system calls and resides in the address space of the process that created it.

Any process wishing to communicate through this region must attach it to it's own address space also through system calls. Once the OS creates this share memory region, it no longer manages what processes do wiht it

The processes are also responsible for ensuring that they don't write to the same location at the same time, otherwise they could encounter race conditions

While using chrome, multiple processes are created even if we are only using a single tab. Any chromium base browser is a prfect example of a modular system which relies on inter-process communications. Dynamic web pages often contain JavaScript which can sometimes come with bugs that could potentially crash the browser.

To address this problem, chromium uses a shared memory approach, *dividing tasks into 3 types of processes*
1. Browser
Browser process manages the user interface and I/O operations and is only created once when chrome starts

2. Renderer
Rendereer processes handle webpage contents such as HTML, Javascript and images, with a new renderer process for eachopen tab

3. Plug-ins
Plug-in processes manages specific plugins like flash, QuickTime and PDF readers

This isolation ensures that if one tab crashes, only it's renderer process fails, leavingother tabs unaffected

Other applications that use share memory are simulaiton software game engines, Database Managementsystems and Deep learning frameworks


## Message passing
Memory sharing puts extra burden on programmers.

An alternative mechanism is for Operating system to provide a mechanism that allows processes to communicate and synchronizetheir actions without sharing the same memory address space. 

Address spaces can remain isolated and instead of writing to memory, processes can communicate by sending messages. 

Popular message sendng mechanisms include pipes sockets and Remote procedure calls. The general concept is as follows. A message passing facility provides a set of basic operations.

Eg. suppose we have two processes A and B, if process A wants to send messages to process B, it must invoke a system call to request that the OS establish a link with process B. This link serves as a *logical pathway* through which messages are sent.

It's logical pathway... *What really happens is the OS's kernel creates a Queue in it's own address space*, and this queue will serve as a mailbox where process A can send messages and process B can recieve them. Foe a full duplex communication, a mailboxcan be implemented with two queues, allowing both processes to send messages to each other simultaneously wihtout conflict.

Since the mailbox resides in the OS address space, user process shouldn't be able to access it. And it's true... processes can't directly read or write to mailboxes, thus the OS provides system calls for *atleast two operations* send() and recieve()

Earlier Mach Operating system treated processes as tasks and had a very specific name for the mailboxes... *ports*
Messages are sent to ports, not directly to processes.
Two processes can have more than one communication link, and not all communication links are associated with exactly two processes. A process may keep an open port to recieve messages from any other process. This type of port is called a listening port. And it's purpose is to handle special messages called connecetion requests to establish new private communication links between processes

Since it doesn't require for processes to share the address space, processes don't even need to be on the same machine to communicate

This requires a more complex underlying implementation such as networking capabilities to establish a connection between computers, this involves driver level programming for components like network interface cards

For two computers talking, the server usually listens on a known port, while the client gets a temporary local port. They don’t need matching port numbers. The client’s first packet carries its source IP and source port, so the server knows where to reply. With TCP, that information is used as the connection is established.






# Why are threads needed on a single core processor?

A process is defined as program in execution. But it does not mean that the process is always using the CPU even if the CPU is allocated to that process

Eg. A process might be waiting for an IO resource, in that senario, allocating the CPU to that process would be inefficient because it can't execute instructions until the requested IO reource is ready. So it makes sense to allocate the CPU to a different process, one that is ready to execute instructions 

# The algorithm that makes our computer feel smoother
General purpose Operating systems prioritize response time, ensuring that interactive applications stay smooth even under heavy load

CPU Sheduling is a technique which is used by OS to determine which task or process gets to use the CPU at a given time, based on a specific criteria


Scheduling criteria
1. CPU utilization
Measures the percentage of time the CPU is actively execuing processes as opposed to being idle
2. Throughput
3. Turnaround time
4. Waiting time
5. Response time

### FIFO 
OS maintains a FIFO queue which stores the PCB of process. When a process is created it's PCB is pushed obto the tail of the queue. When the CPU is free, it is allocated to the PCB at the head of the queue. But we don't wait until a process is finishe to start the next



Instead of allocating the CPU to a process until it terminates. the scheduler should allocate it only until the process's current CPU burst ends. Achieving this behavioour makes the implementation of our scheduler a little more complex, because now we need to consider that processes can be in different states. Every process begins in new state



# Bit shifting
 bit-shift operations can alter text as a basic example of encryption . Applying a left round shift to the bits of the lowercase letter i changes its ASCII representation to character 180 (an acute accent symbol), turning readable text into scrambled characters that can be reversed to recover the original message (8:34–9:11). He cautions against using such a simple shift scheme in real projects, noting it only illustrates how bit shifts appear in cryptography and encryption libraries



# Why pyhton is removing GIL
It all comes down to the risk of concurreny. 

If two threads running concurrently share mutable data, there's a chance they might try to read from and write to that data at the same time. THis is called Race condition. The solution to it is complicated. But at high level it comes down to a special kind of variable known as a *mutex lock*

The shared variable is placed inside a box protected y a lock. If a thread wants to access the variable, it must first acquire hte key and entr inside that protected box before start interacting with the variable. Since there is only one key, only one can hold the lock at a time. Any other thread won't be able to modify the variable because it doesn't have the key. It must wait until the lock is released, which only happens once the current thread is done modifying the variable. Also without the key, a thread won't be able to read the variable. It has to wait till the current thread releases the lock.

CPUs can't understand python code directly. We run python interpreter(written in c) that interprets python code. Every line of python code corresponds to a series of C routines that eventually run on the hardware.

The official python interpreter takes the most straight forward approach, for every python thread that is spawned,  the interpreter creates a corresponding OS thread in it's C code. It sounds simple but it comes with some serious caveats. If the interpreter itself runs concurrently, it's internal machinery should be shared between threads. Race conditions don't affect the python script directly, they affect the C code tht interprets that script. And if the interpreter misbehaves, the scripts it's running wil almost certainly misbehave as well

Say the interpreter uses a data structure like a hashmap to store the values of the declared variables. When runnning a script, every time a variable is created, it's represented internally as a custom structure inside the interpreter, and that structure is inserted into the hash map.

Later, when that variable is needed, the interpreter looks it up in the hashmap to retrieve its value. 

Imagine when two pyhton scripts run concurrently and that hash map isn't protected in any way. If both pyhton thead creates a variable at the same time, from the pov of each interpreter thread next available slot where to puth that value in hash map appears to be the same one. 

As a. result the C code can end up inserting both variables into the same location. Two variables were created by the python scripts, but only one of them was actually recorded by the interpreter. If the overwritten variable is accessed later, the interpreter will try to find it in hashmap, fail to do so, and raise an error(Variable not declared), even though the variable ws correctly declared earlier in the script.

If the hashmap was protected by mutex, the situation would be very different. Only one thread would be allowed to access the hashmap at a time.

ONe thread will acquire the lock, determine the next available slot, insert/read it's value, and release the lock. THen the other thread would acquire the lock, see the updated state of the hashmap, proceed accordingly.

Every time a line of python code is interpreted and access to the hasmap is required, this mechanism guarantees that only one thread inside the interpreter can access the hashmap at any given moment


If interpreter were to allow concurrency by using concurrency, data structures, collections and any components susceptible to race conditions would need to be protected.

Instead of using a dedicated mutex for every one of these components, the official python interpreter uses a single global mutex to protect the entire interpreter core, the part that executes pyton code. This is *Global interpreter lock*

So anytime python scripts wants a thread to be spawned, the interpreter spawns a real Operating system thread. But because the entire interpreter is protected by this single lock, any thread that wants to execute Python code must first acquire it. And since there is only one lock, only one thread can interpret python code at a time.

The result: No parallelalism is possible in Python threads. The limitation is not inherent to python as a language, but to it's interpreter known as CPython.

Different interpreters ike RustPython can perform parallel work(across cores)

### Why was this design choice made in the first place
Python wasn't written keeping in mind of asynchronisation and parellelism. There was no concurrency and parellelism or threads

When pyhton was released in 1991, threads weren't really that popular, but a few years later all OS suddenly started shipping with a thread API. The creators of it thought for python to support this feature

But the nice thing was that if we were using sockets from pyhton, then all the things we can do wrong with sockets in C would automatically give clear error message


Imagine you are developing the Python interpreter itself in C.

Your interpreter is responsible for creating Python objects, allocating memory, modifying lists and dictionaries, maintaining reference counts, and deleting unused objects.

Without the GIL, suppose two threads running on different CPU cores simultaneously modify the same Python list. One thread increases the list's size and reallocates its memory, while another thread is still accessing the old memory location. This could cause memory corruption or crash the interpreter.

To prevent this, you, as the interpreter developer, would need to:
- Introduce locks around shared internal data structures.
- Decide when each lock should be acquired and released.
- Prevent deadlocks, where two threads wait indefinitely for each other's locks.
- Ensure that memory is not deallocated while another thread is accessing it.
You would have to consider these problems throughout the interpreter's implementation.

With the GIL, you introduce one global lock. A thread must acquire it before executing Python code and accessing most Python objects through the interpreter. Consequently, you don't need separate locks for every internal operation.

This substantially simplifies the interpreter's implementation.

But the drawback is enormous for CPU-intensive applications. Even if your computer has eight CPU cores and your Python process has eight threads, only one thread can execute Python bytecode at a time in conventional CPython.

Essentially, CPython traded multicore parallelism for simpler internal memory management and synchronization. Java's JVM developers took on more of that synchronization complexity to enable parallel execution.


In C and C++, programmers generally have more responsibility for managing memory and synchronizing threads. Python was designed to abstract away much of that complexity.

When multicore processors became widespread in the mid-2000s, the GIL became a much more significant limitation.

By then, Python had a large ecosystem of libraries that depended on the GIL's behavior, making its removal difficult without breaking compatibility.


So it wasn't that Python's developers didn't know how to implement parallelism. It was an engineering trade-off that made sense at the time but became increasingly restrictive as hardware evolved.


Loading from disk is mostly an I/O wait. The storage device transfers data into RAM, while the CPU can run other work. The CPU still does some work to start and finish the read. And if it’s a JPEG or PNG, the CPU often decodes it too. But with a normal blocking read, your particular thread waits, even though the CPU can work on something else during that time.

# How CPU interacts with so many devices

In the same way CPU interacts with memory through a bus, a set of "wires" interconnecting their pins, it is logical to think that I/O devices also communicates with the CPU through a aphysical wired connnection... but it's not the case

I/O devices are much slower than the CPU. Leave the CPU for running programs


CPU doesn't control I/O devices, it communicates with them

Since I/O devices have their own microcontrollers, they also come with some form of onboard memory. This can be as simple as latches, flip-flops or small register files inside the controller logic, and for more complicated devices, it might even include dedicated DRAM chips

Memory-Mapped I/O (MMIO) exposes an I/O device controller's onboard memory (such as registers, latches, or DRAM) within the system's memory address space so the CPU can interact with devices using standard load, store, or move instructions

A device is assigned a specific memory address range, and extra routing logic (such as comparators and demultiplexers) determines whether an address on the bus targets main memory or an I/O device






# Git
Git is Content adressable file system, it's a key value store where we can insert any type of content and get back a *unique key* that we can later use to retrieve that content

This store is often called object database, and the values are called objects. The key is generated from the object's content using *SHA1(object)*. Which gives us 160 bits long value.

Same objects have the same key, different objects have different keys. Also, git *compresses* the contents of the object using zlib library to save disk space.

The object database is stored in .git/objects and contents of each object are stored in a file. The object file is named after its key

The first byte of the key is used to name the subdirectory and the remaining part is used for the actual file containing the object

The reason why git creates subdirectories is to reduce the number of files per folder, given some file systems for example FAT32 only allow roughly. 65000 files per folder.


>>> git hash-object gitt/notes.md -w
db5d73eebd617763fba8dd5ffea76755514e7a99

We can use *git hash-object* command to store the files in the object database. To see the contents of the file we can use *git cat-file blob* and then pass the ID which is the key that we got when storing the object in the object database.

Note that we are just storing the contents of the file, but not the file name or any other metadata. This type of object is called blob. We can change our working file and store it again, it will have different ID

There are other object types in git
### Tree
Tree solves the problem of not having file name associated with the blob.

We can think of a tree as a directory in a file system. It consistes of other directories or files which in git terms means that the tree consists of other trees and blobs. We can inspect one of the trees with *git ls-tree* command

>>>  git ls-tree b755db
100644 blob 0d2d38687ad4328a577b520a4a472ab118e9ce73    .gitignore
100644 blob 6324d401a069f4020efcf0ff07442724b52f47c2    .python-version
040000 tree 0d6649c9370ac8d60d9d7ad433313d08dd4e9aee    BigData
040000 tree 29eda5af76298cc77605b5d873dd9af762bc23ce    CPU_GPU_CUDA
040000 tree b2a809a8c28194f15a9b1267acfcbe5e6874fcf7    LLM_Evals
040000 tree f27375b509a03dd4cf11e63531320765253f42b6    Langchain_langgraph
040000 tree de0c7dabb6c2c184c356da6c872ea53f7126440a    RAG
100644 blob a42908c0bf087a26f233d2d352c24309402ff472    README.md

All the folder show up as trees and the files show up as blobs
A blob stores a file’s contents—just the data, not its filename.

The object folder:  It's all our past versions of stored files all compressed into this folder in different subfolders so they can be quickly found and picked up again

When we do git commit, it takes all our current files, compresses it with zlib library and store them in those folders and uses SHA1 hashing to get a unique name for that particular object.

It creates 3 types of objects
1. It basically creates an object for commits
2. Creates an object for a view of the folder
3. Creates an object for each file


===========================================
*DISPLAY OBJECT TYPE*
>>> git cat-file -t 44f8dc6078e 
tree
>>> git cat-file -t ec2188368c8f
commit
===========================================
*PRINT THE CONTENT*
>>> git cat-file -p ec2188368c8f 
tree 44f8dc6078e7c34c10fc2c1119470ce3e7c10060
parent cf18549bba3f2f1fba4e278b90a2bc621b2f493e
author Prakhar Singh <prakhars156@gmail.com> 1798298099 +0530
committer Prakhar Singh <prakhars156@gmail.com> 1798298099 +0530

GIL basics explained
===========================================



>>>  git cat-file -p 44f8dc6078e 
100644 blob 0d2d38687ad4328a577b520a4a472ab118e9ce73    .gitignore
100644 blob 6324d401a069f4020efcf0ff07442724b52f47c2    .python-version
040000 tree 0d6649c9370ac8d60d9d7ad433313d08dd4e9aee    BigData
040000 tree 29eda5af76298cc77605b5d873dd9af762bc23ce    CPU_GPU_CUDA
040000 tree b2a809a8c28194f15a9b1267acfcbe5e6874fcf7    LLM_Evals
040000 tree f27375b509a03dd4cf11e63531320765253f42b6    Langchain_langgraph
040000 tree de0c7dabb6c2c184c356da6c872ea53f7126440a    RAG
100644 blob a42908c0bf087a26f233d2d352c24309402ff472    README.md
040000 tree 08626dfaf6194a6a057c252a377853b390e7834d    Redis
040000 tree a06ffed9f01a8661f268135d48a45d519ae9566e    System_Design
040000 tree f64090c8f1614110140d12658f96d35c1ea2f298    asyncio
040000 tree e900f3d01e329c3f911f179973614fd5949c072e    databaase


Git stores project history in one object database inside the dot-git objects folder. Blobs hold file contents, trees connect names to blobs and subtrees, and commits point to a snapshot’s top tree and earlier commits. Branches are movable names for commits. Together, those links form a directed acyclic graph, with unchanged objects reused.

tree is the object which is the view of the folder
parent hashis the previous commit, useful if we want to go backwards in time

Unfortunately, commit IDs are SHA1 values which are not quiet user friendly and are difficult to remember. To solve this problem git introduces a branch, which is just a referance to a commit and we can give it any name.

Nex time we want to look at the project state, we can refer to it via a branch name instead of commit id.

Commits are immutable because their IDs are computed from their content. If the content changes, then the ID will too change
Branches are mutable, so we can change them at any time. Infact each time we commit a change to the git repository the current branch is automatically updated to reference the latest commit.

A commit is a snapshot of the project with additional informations such as author, time, previous commit etc

*git init* creates a .git repository; it doesn’t sandbox the Git process. Normally, Git works within that repository, but the process still runs with your user permissions. So anything else your account can access isn’t blocked just because it’s outside the project.

*.git/index* is Git’s staging area, stored as a file. When you run git add, Git records the file’s current contents and path there, pointing to the stored object. Then git commit uses that staged snapshot to build the next commit. It’s what lets you choose some changes for the next commit while leaving other edits unstaged.

The index file is Git’s staging area, stored at .git/index. It records the exact snapshot you’re preparing for the next commit: each path, its blob hash, and some metadata. git add updates it; git commit turns it into trees and a commit object.

the contents of object files are zip encrypted

git database is just flat list of objects, but the speciality og git is that it has the internal knowledge to all the pointers to get the correct version

Your main confusion was whether Git stores changes or complete versions, and which object stores what. Git commits snapshots: blobs hold complete file contents, trees hold names and folders, and commits point to the root tree and parent commits. The index is the staging file: git add stores or reuses a blob and maps the path to it; git commit creates the trees and commit object. You also mixed up branch history: a branch is a movable commit pointer, while HEAD identifies the current branch or commit. And separately, Git inherits your user permissions; git init does not sandbox it.


A commit is created at whatever HEAD points to. Normally HEAD is attached to a branch, so the new commit becomes that branch’s new tip. In detached HEAD, the commit is still made, but no branch moves to it.

If you want to load an old snapshot, without continuing a branch, use detached HEAD. It updates your files to that commit, while leaving your branches where they are. Or you can switch to an existing branch if that branch already points to the snapshot you want.

Your project view follows your own HEAD. Normally, HEAD points to a local branch, which points to a commit; in detached HEAD, it points directly to a commit. Your files reflect that commit, plus uncommitted edits. Origin slash HEAD is different: it’s mostly a convenience pointer to the remote’s default branch, and usually doesn’t affect your files or normal day-to-day work

###### Technically commit never knows which branch did it
Exactly. A commit stores its snapshot, parent commits, author, message, and so on—but not “I belong to branch X.” Branches are movable names outside the commit, and the same commit can be reachable from several branches—or none.


a tag is a name Git uses to mark a meaningful point in history, usually a commit like a release. There are two types. A lightweight tag is only a reference whose stored value is usually the target commit’s ID. An annotated tag adds a separate tag object containing the target ID, tagger, date, message, and maybe a signature. That object is immutable. The tag name itself is a reference, so Git can technically move or delete it. Moving an annotated tag creates a new tag object, then repoints the name. But because tags are meant to be stable—especially after sharing—treat them as fixed.

A branch name simply resolves to its tip commit. So you can merge a branch name, or a specific commit ID. Git then brings in the reachable history that main doesn’t already contain.

### Git merge
Git merge takes two diverged branches and ties them together. It keeps every single commit from both branches exactly the way they were, then it adds one brand new commit called a merged commit. This new commit has two parent commit, the latest commit of/on branchA and latest commit of/on branch B. Together they represent the exact moment the work joined back together. The history keeps it's branch shape.

However heavily merged repositories can become hard to read. This problem is solved by git Rebase

### Git Rebase
A git Rebase literally changes the history of our repository. It lifts our feature commits off the original starting point, then it replays them one by one on top of the latest main branch. And because these commits are applied to a new location, git generates a completely new ID for each replayed commit. And then history is then written into one straight line *completely removing the branch shape*

For a while, the reflog can point to the old tip, and git range-diff can compare old and new commit series. But if the old commits are eventually cleaned up and no other record exists, you can’t reconstruct the exact old history from the new commits alone.

The author is who originally wrote the change. The committer is who created that particular commit object. Usually they’re the same. But after a rebase or cherry-pick the author can remain the original person, while the committer is the person who replayed or applied it.

For each commit being replayed, Git typically does a three-way merge—using the old commit’s parent, the old commit, and the new tip so far. It creates a new commit, then repeats. That’s why rebase can stop for conflicts multiple times, while a merge usually resolves them once.

It is useful when we are tiding up our local branch. It is highly useful *right before we open a pull request*

No, you are not understanding my question .I'm asking , that my friend's branch hasn't been merged in origin main .But what if I fetched it ,and in my local uh git repository, I merged my friend's branch into origin main ,and then I pushed it  into GitHub ,what will happen then
Let me trace that exact pointer path.

Yes. More precisely: after fetch, if you check out origin slash main directly, you’re detached. You can merge your friend’s branch into that detached HEAD. Origin slash main itself still doesn’t move. But if you then explicitly push HEAD to origin’s main—git push origin HEAD colon main—and GitHub accepts it, GitHub’s main will include your friend’s changes. That can happen even though nobody merged it on GitHub or used local main. Branch protection or permissions may prevent that push.

Yes. You can move any local branch to any commit available in your local Git object database, including commits downloaded through git fetch. Be careful, though. Moving a branch can leave its previous commits unreachable from any branch.


Remember, a pull request is not the same as git pull. It is a GitHub mechanism for proposing, reviewing and merging changes from one branch into another.

On shared team repositories, direct pushes to main are usually rare. You push a feature branch, open a pull request, run checks, review, then merge. Direct pushes may be okay for solo projects or an approved emergency fix.

For HEAD, run *git log HEAD* For a branch, run git log main, or replace main with your branch name. Plain git log also starts from HEAD.