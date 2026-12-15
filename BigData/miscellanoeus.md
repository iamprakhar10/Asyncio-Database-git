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