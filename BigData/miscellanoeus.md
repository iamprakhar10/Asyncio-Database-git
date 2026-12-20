1. Instructions are decoded and interpreted by control unit

2. WWW(World wide web) is not same as the internet even though people use them interchangibly. It runs on top of the internet, it's is a huge distributed apllication running on millions of servers worldwide, accessed using a special program called a web browser.

The fundamental building block of world wide web(or web for short) is a single page. It is a document containing content which can include links to other pages  


A C compiler like GCC or Clang is a regular executable file full of machine instructions. You run it, it reads your C code, and it writes out another executable file, your program. The fun part is, compilers are built the same way originally, just compiled earlier by some other compiler or handwritten in assembly a long time ago.


An executable file is mostly binary, yes, but not just raw instructions. There's also metadata in there, headers, section tables, maybe libraries to load. The OS loader reads that wrapper, then maps the right machine code into memory. So it's binary plus structure, not just a flat stream of ops.


A powerful processor makes a computer fast, but a well-optimized operating system makes it feel smooth. Apple was good at the second even before it started designing its own Mac processors.

Suppose you're inventing C. At first, you'd write a simple C compiler in a language the computer already understands, like assembly. Then you can write a better C compiler in C itself, and compile that using the first compiler. That's bootstrapping. So yes, at the beginning there's usually some assembly or even manual machine code. Then the language becomes self-hosting once its compiler can compile newer versions of itself.
Historically, C wasn't created entirely from scratch. Dennis Ritchie developed it from an earlier language called B in the early 1970s.

A thread is like a worker inside a program. One program can have several of them, so it can do multiple things at once, like a browser playing music while also loading images. They share the same memory, which makes them fast, but also risky, if they touch the same data at the same time.

Multithreading means multiple threads inside one process, sharing memory. Multiprocessing means separate processes, separate memory. Threads are lighter and faster to start, but easier to trip over each other because they share data. Processes are heavier, but safer from accidental interference and some crashes. And with multiprocessing, you also get true parallelism without fighting over one process's limits.

GIL, Global Interpreter Lock, means only one thread runs Python bytecode at a time inside one process. So threads don't speed up CPU-bound Python code, but they still help when you're waiting on I/O. For real parallel CPU work, use multiprocessing to get multiple interpreters.
People often mix them: threads for waiting, processes for crunching.

Asynchronous programming: Multiple tasks share an event loop and voluntarily give up execution when they reach suitable await operations



###### Garbage collection
if we go back to older programiong languages, if we want memory for our
program, we have to ask it and release it ourself. There are two primitives
1. Malloc: which lets us some quantity of memory and Operatin system will(simplifying it) will then reserve a physical part of our RAM chip
for our program to use and then 
2. Free: says that "I'm done with the memory", however big it was you can have it back and we will free that physical part of our RAM chip


C doesn't give us full control over the memory
Not full control in the absolute sense. You can precisely manage what the OS gives you, but the OS owns physical memory and enforces limits. You get power over your slice, and with that comes responsibility.

Think "one program can start one or many processes; each process can have many threads; cores run threads."

Separate processes get separate memory by default. They can talk through pipes, queues, shared memory, but it's explicit, not automatic. In contrast, threads inside one process share that process memory by design.

Cores run threads. One process can have many threads on many cores, or many processes can each have one thread. Cores don't imply process count.

Picture one box labeled "Java process." Inside that box, several threads. The OS can put those threads on different cores at the same time. You don't need extra processes for that. One thread runs on at most one core at a time. Multiple threads can run on multiple cores. That's all inside the same process

In Java, threads give you both concurrency and parallelism, if you have multiple cores. In traditional CPython, threads mainly give you concurrency, not CPU parallelism because of the GIL


###### So if I have written program in Python there it is possible that it's running on multiple cores
Yes, absolutely. A Python program can use multiple cores if it uses multiprocessing, or if it calls native code like PyTorch or NumPy that spins up threads across cores, or if it's running on a free-threaded Python build. Even though the GIL stops normal Python threads from running bytecode at the same time, native extensions can release the GIL and run in parallel. So with PyTorch on CPU, you might be using all your cores even though you wrote the code in Python

###### How do NumPy, PyTorch and scikit-learn uh uh surpasses the boundaries of GIL

They don't bypass it. They release it while running heavy work in compiled code.. Imagine you call a NumPy matrix multiply. Python hands it to fast C code, the GIL gets released, and that C code can use multiple threads on multiple cores. Same idea in PyTorch and scikit-learn. Python just orchestrates. The heavy lifting happens in native code that can run parallel.

In Java, multithreading is usually the default for parallel work. Multiprocessing shows up when you specifically want isolation or separate control, not just more cores.

CPU-bound parallelism, that's generally correct.
- Java: Multithreading is usually preferred. Multiple threads within one JVM process can execute simultaneously on different CPU cores.
- Python (traditional CPython): Multiprocessing is usually preferred because the GIL prevents multiple threads from executing Python bytecode simultaneously.



PyPy is an alternative implementation of the Python programming language. It's not a different programming language.

Remember, Python is a language specification, while CPython and PyPy are two different programs that execute Python code.

Why was PyPy created?
Traditional CPython primarily interprets Python bytecode. PyPy uses a Just-In-Time (JIT) compiler to identify frequently executed code and translate it into optimized native machine instructions


###### What makes "python" interpreted language
Python gets called "interpreted" mainly because of what happens after bytecode exists. That bytecode is fed into the Python Virtual Machine, and the PVM interprets it, meaning it reads bytecode instructions one by one and dispatches prewritten machine code inside CPython. Before that, compiling to bytecode is just a lightweight compilation step. By itself, it doesn't make it interpreted. And also, the language itself isn't interpreted or compiled, it's the implementation strategy. If CPython stopped at bytecode and never executed it, that wouldn't be interpretation yet. The "interpreted" label comes specifically from the PVM executing bytecode by inspecting and dispatching instructions at runtime rather than turning your whole program into optimized machine code ahead of time

Java source compiles to bytecode too, then the JVM can interpret it at first. But when it notices hot code, it JIT-compiles that to native machine code and reuses it. That's why long-running Java code can get much faster than plain interpreted bytecode in CPython. Both start with bytecode, both can interpret, but Java standardly adds JIT as a big performance lever. So "interpreted" in both cases refers to that runtime bytecode execution step, not just the fact that bytecode exists

Imagine we have this simple loop. Add 2 to a number, a million times. In Python, you write it, run it, and CPython first compiles that text into bytecode. Java does something similar: your text becomes JVM bytecode. So far, both have a compact list of instructions in memory. Now the difference. In CPython, a big while loop inside the interpreter keeps reading one bytecode, figuring out what it means, and calling prewritten C code to handle addition. It does not create new machine code for your loop. Each time through, it also works with Python integer objects. Meaning it may allocate a new integer, update references and so on. So inside RAM there are lots of little objects and pointers being shuffled around. In Java, the JVM may start by interpreting too, but quickly notices the loop is hot. It then JIT compiles that loop into machine code and stores that machine code in memory. From then on, the CPU just runs those native instructions directly, often keeping your int x in a CPU register. That's a tiny storage slot inside the CPU itself. So instead of "create new integer object, update pointers," it's more like "add 2 to this register, jump back." That saves an enormous amount of work each iteration. So "why is Java faster?" Not just "JIT magic," but because after warming up it removes the interpreter from the loop and uses primitive ints instead of heap objects. Python stays flexible and dynamic, which costs extra checks and object handling every time through the loop. That's the core reason a long tight loop is much faster in Java after warm-up.

# Why some projects use multiple programming languages
There are projects where components written in different programming languages are meant to run together as a single process. How is this possible?

First let's only consider programming languages that compile down to machine code
GO, Rust, C, C++

Generally each programming language has it's own dedicated compiler, runtimes and memory models

what confuses us is that compilers are just tools that turn source code *directly* into executable files. It does that but it's just the final result of a much more complex multi-step flow which we don't see

Pre-processor ---> Compiler ---> Assembler ---> Linker

Pre-processed code is converted into assembly language 
MYTH BUSTER: A compiler doesn't always convert source code into machine code.

Many compilers convert source code into an intermediate representationlike assembly or even into another programming language

Assembler can be thought as another compiler, but it takes human readable assembly code from previous phase and translates into machine code. The result is called an object file.

This object file isn't runnable yet, GCC still needs to resolve the position within binary where functions(like printf) will be placed. So that library also needs to go through the same compilation steps

Which brings us to final step
Linking...
At this stage, we may have multiple object files(main.o, stdio.o etc), some from our codes, other from the libraries we used. The linkers job is to combine these object files into a self containing executable. There are 2 ways to do this
1. Easy methood
Take the machine code of each required function from the library and copy it into final executable-->*static linking*. Everything will be self contained and ready to run whenever we want
2. *Dynamic linking*
Tihnk about how many programs on our systems use the print function from the standard library, if every one of those programs statically inculded it's own copy of the function, we'd end up withthousands of identical copies stored across our disk.

Therefore libraries are precompiled into a special type of file(.so extension on linux) called a dynamic shared library. These files are similar to executable files. The key difference is that they don't contain an entry point to start execution. As libraries typically don't have main function which is used to start the execution.


Compilers like GCC are configured by default to hide these steps. They just show us the final result -> the executable
*This is HUGE, because it means we can write part of our code in assembly, pass it to the compiler at different stages, and the linker will take care of mixing them together in an executable file*

This method is used by many systems like Linux Kernel, ffmpeg, open SSL, etc They often contain c for logic but fall back to assembly when performance really matters

What we casually call GCC(GNU Compiler Collection) as a C compiler isn't ust one compiler. It's a tool chain, a pipeline of tools that are executed in sequence. It aslo supports C++, Objective-C, Go, Fortran

Unlike assemby, which is already embedded in the C Compilation pipeline, Fortran has it's own pipelin, compiler and sometime even it's own run time dependencies
So combining different languages to an executable comes down to the linker. The different languages involved
don't even need to come from the same compiler suite as GCC. Take Rust for example, it has totally different tool chain form C. What we care is when it comes time to produce the final binary, Rust too relies on a linker.


### So if we want to call a Rust function from C, here's how we do it
We implement the function in rust, we compile the rust code into a static or dynamic library. We declare and use the function in C code, then we compile the C code and link it with the Rust compiled library

Note:
Let's say we have two high level languages A and B. Just because both of them have a final linking phase doesn't automatically mean they can be correctly linked together into one executable(Conventions can be different, what if they use different registers? Valid machine code is noth the final solution)

Both sides must aggree on how to talk to each other. These types of low level rules are defined by Applicatoion Binary INterface, it defines how different components of binary code interactwith each other through the hardware. So producing object files is not enough, atleast the part of one which interacts with other must conform to the other's ABI expectations

Modern languages provide tools, keywords and compiler flags to amke this process easier

Eg, C --> extern int is_prime(int n):
Rust -->#[no_mangle]
pub extern "C" fn is_prime(n: i32) -> i32

Every language has it's own way of doing this.
But at compile time, these all serve the same purpose.
They tell the compiler: "This function will interact with code written in another language, please make sure the generated assembly follows the expected ABI"

# How real projects mix compiled and interpreted languages

We create a process(python interpreter, not python script). Once the interpreter is running, it recieves our script's file name as an argument, opens the file

Our python script doesn't become a separate process. Code written in interpreted languages is not meant to become it's own process. It becomes *data* that another process(interpreter) will read analyze and execute on our behalf

a ".py" is to a python interpreter(python.exe) what a 
".mp4" is to VLC(vlc.exe)

these files are consumed by another program that know what to do with them

THe machie code inside the interpreter executable instructs the CPU to read our script, break it down through several internal steps, and eventually transform it into data structures that represents our program. *Both compilers and interpreters performs this parsing step*, the difference is what they do afterwards.

A compiler takes that structured representations and translates it in machine instructions that will be executed later
Interpreting meaning: Analyzing the input code and deciding what actions to perform based on what we find in that code. If interpreter sees the "+" sign, it performs the addition. Writing an interpreter means writing a code that will run other code

*The interpreter itself isn't magical, it's an executable sitting on disk, which means at some point it was compiled from source code. All the code of interpreter that parses the script, evaluates expressions, handles variables, classes, types, and every otherfeature of the language is written in another compiled language*

The official python interpreter(CPython) is written in C. 

*Therefore every interpreted language project is already a multi-language project, we may not notice the compiled part because it comes pre-compiled as an executable file*

### In interpreted languages, how do we represent variables? how do we store and retrieve them
there are countless approches, but one simple method is to define a type that represents the possible values a variable can hold. 

A variable could be a number, a string, a boolean, and in a real interpreter, it could also represent arrays, objects, classes and more

message = "Area is: "
pi = 3.14159
e = 2.71828
area = pi*(radius ** 2)

interpreter parses into a tree, during execution, the interpreter evaluates the expression, once it has the reult it creates a new instance of the type we defined.

But now the interpreter has to remember this value for the future use. To do that *it creates a collection beforehand*, like a hashmap. Once a variable is created, it stores it's value in the map using it's name as the key.

Structures and collections like these are used by interpreters to represent everything, not just varibles, but functions, objects and more. There's no reason we can't add more compiled code that acceses those same internal structures.

Eg. we can add additional compiled code tht exposes these collections/structure . This means we can write performance critical routine in the compiled language, access values defined in the interpreted language, extract the value from teh structure, use it to compute the value, wrap the reult withn the structure interpreter uses to represent values and then insert it into interpreter's table.

Once that is done, the interpreted language can see and use that variable exactly as if it had been produced by itself. This can be done not only with variables, but functions

*We don't mix interpreted language with the compiled one. We mix the compiled language with thr interpreter, and that's how both worlds end up working together inside the same program*

While calling the interpreted language from compiled code involves embedding the interpreter, doint the opposite, i.e. calling compiled code from interpreted language is not achieved by embedding a compiler.

A compiler translates code, it doesn't run it. So embedding one makes no sense in this context

Calling compiled code through an interpreted language is usually dine through a technique called *Foreign Function Interface*. It simply means we declare funtions in the compiled language and the interpreted language is able to call them as if they were native

These things involve adding extra code to the interpreter to expose it's internals and allow it to interact with external compiled code. This creates a problem, if the interpreter comes pre-compiled, we can't modify it. We'd need the source code, patch in the extra functionality and recompile the whole thing...

Fortunately, designers of modern interpreters know this. THe deliberately expose parts of the interpreter's internal machinerythrough a public API, allowing external code to integrate without modifyign the interpreter itself.