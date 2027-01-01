# 1. How are variables stored in CPython?
Consider this Python code:
name = "Prakhar"
age = 26

When you execute this program, CPython has to maintain two things:
- The actual objects containing the values.
- Information about which variable name refers to which object.
At the module level (outside functions), CPython uses a dictionary called the *global namespace* to maintain these associations

              GLOBAL NAMESPACE
             (Python dictionary)

             Key          Value
          ┌─────────┬────────────┐
          │ "name"  │  0x2000    │
          ├─────────┼────────────┤
          │ "age"   │  0x3000    │
          └─────────┴────────────┘

              OBJECTS IN MEMORY

          Address: 0x2000
          ┌─────────────────────┐
          │ Type: str           │
          │ Length: 7           │
          │ Value: "Prakhar"    │
          │ Other metadata      │
          └─────────────────────┘

          Address: 0x3000
          ┌─────────────────────┐
          │ Type: int           │
          │ Value: 26           │
          │ Other metadata      │
          └─────────────────────┘

The addresses are illustrative. Internally, the dictionary also holds references to the string objects representing its keys.

So yes, the variable name "name" itself exists as a string object in memory at the module level.          
-------------------------------------------------------
>>> import numpy as np
>>> name = 'prakhar'
>>> age=26
>>> globals()
{'__name__': '__main__', '__doc__': None, '__package__': None, '__loader__': None, '__spec__': None, '__builtins__': <module 'builtins' (built-in)>, 'np': <module 'numpy' from '/Users/prakharsingh/Desktop/Asyncio_database_Git/.venv/lib/python3.14/site-packages/numpy/__init__.py'>, 'name': 'prakhar', 'age': 26}
-------------------------------------------------------

You can even create a variable by directly modifying this dictionary.

>>> globals()['city'] = 'jabalpur'
>>> city
'jabalpur'

# 2. What exactly is an object in CPython?
Since CPython is primarily written in C, Python objects are implemented using C structures.

A simplified version of the common object header looks like this:

typedef struct {
    Py_ssize_t ob_refcnt;
    PyTypeObject *ob_type;
} PyObject;

- ob_refcnt maintains reference-counting information.
- ob_type contains a pointer to the object's type.
Different Python objects have additional fields depending on their requirements.

For example, a simplified representation of a string object would contain:
String object
├── Reference-count information
├── Pointer to string type
├── Length
├── Hash information
├── Encoding-related information
└── Actual characters

This is why a Python integer generally consumes considerably more memory than a C integer.

# C
1. The text segment of program is also called commonly called as the code segment, it contains the instructions to execute the program. *Text segment is read only*, so nothing can change the instructions of the program while it is running. It's also of a fixed size and is read directly from the executable. This is also the section which srores any literals present in our code

2. Static memory, it's divided into initialized VS uninitialized data
Initialized data segment: Someti,es abbriviated to just data segment, holds initialized global and static variables. These are globals and statics that ahve set values in the code. *Directly readable from executable and is fixed in size*. This segment is ead write asseccible

UnInitialized data segment: or BSS(Block started by symbol) segment stores uninitialized globals and statics. The assembly directive BLK or block...

theya re separate from text/code as it will make loading of the executable faster


3. Heap segment is variable in size, it can grow and shrink, we as programmers can decide how it grows and shrink. We do by using functions like *malloc* and *free*.
Tthe downside is the potential for memory leak and other memory errors if not managed properly. It's used to handle dynamic data structures like linked lists whose sizes can't be determined at compile time.
Heap grows from lower addresses to higher ones. it uses memory allocator which must find a suitable memory block when asked


4. Stack segment is hte segment that manages function calls, local variables, and arguments. It mimicks the stack data structure. Stack grows from higher address to lower one. IT's memory region is limited to a certain size(1-8MB)

When a function is called, it's local variables and arguments are pushed onto the top of the stack. The location of this new data is kept track of by the stack pointer. And when the function returns it's stack frame is popped from the top of the stack

*MIXING STACK, HEAPS AND CODE WOULD MAKE ACCESS RIGHTS DIFFICULT TO ENFORCE AND WILLL OPEN THE DOOR TO VULNERABILITIES*

Text/code : Readable and executable
Stack and Heap : Readable and writable.

The memory allocation and release in stack is very fast as it is very predictable

Say main calls a function, and that function has a local variable, age. The stack gives that call its own space for age and remembers where to return . If that function calls another function, a new stack frame goes on top. When the inner function finishes, its frame is removed, and execution resumes in the outer function with its own variables still intact. That nesting—last call finishes first—is exactly what a stack is good at.
A stack frame is one function call’s workspace on the call stack. It typically holds return information, saved registers, and any local variables or temporary values that need stack storage. Each active call has its own frame, which is why nested calls can keep their data separate.

*“Stack” is the general data-structure idea: last in, first out. The call stack is one specific use of that idea for managing function calls. In C discussions, “the stack” usually means the call stack, but a program can also implement other stacks for its own data present in heap*

THe heap on other hand is optimized for dynamic and random memory allocation


struct Pastry{
    char *name;
    float weight;
};

struct Pastry new_pastry(...){
    struct Pastry vanilla = {...};

    return vanilla;
}

typedef struct Pastry{
    char *name;
    float weight;
} pastry_t;

Now we can replace *struct Pastry* with *pastry_t

Declaring a pointer type: 
int *pointer_to_thing;

Dereferencing a pointer value: 
*pointer_to_thing = 20;

### Arrays 
Fixed sized, ordered collection of elements. Liek python ilsts, indexed by integers starting with 0.

Unlike python lists, they can only hold elements of hte same type.
They are stored in contigious memory, like structs.

An array name acts as a pointer to the first element of hte array. That means array indexing and pointer airthmetic can be used interchangebly to access array elements

In a computer, all pointers are of same size

### Switch
switch(obj.kind) selects which block of code to execute based on the value of obj.kind.

Let's break it down with an example.
#include <stdio.h>

struct Object {
    int kind;
    int value;
};

int main(void) {
    struct Object obj = {2, 100};

    switch (obj.kind) {
        case 1:
            printf("Integer");
            break;

        case 2:

### sprintf
sprintf() stands for string print formatted. It is a C standard library function that writes formatted text into a character array instead of printing it to standard output.

It is declared in <stdio.h>.
1. Example
#include <stdio.h>

int main(void) {
    char buffer[100];
    int age = 26;

    sprintf(buffer, "My age is %d", age);

    printf("%s\n", buffer);

    return 0;
}

Output:
My age is 26

*Each thread has it's own stack. Heap allocations require sunchronization mechanisms when used concurrently, potentially introducing overhead*

###### What does initialized and uninitialized variable mean in C ? What is the technical difference
An initialized variable is given an initial value when it’s created, like int x equals forty-two. An uninitialized local variable, like just int x inside a function, has no usable starting value. Its value is indeterminate, so don’t read it before assigning it. You might hear “garbage value,” but that’s just a rough intuition. One important exception: globals and static variables are automatically initialized to zero if you don’t provide a value.

###### What are global variables and what are static variables
A global variable is declared outside all functions. It exists for the whole program, and functions can access it when it’s in scope. A static variable also lasts for the whole program, but where you write it changes who can see it. Inside a function, static means the variable is only usable there, but it remembers its value between calls. At file level, static mainly means that name is private to that source file. Both default to zero if not explicitly initialized.

###### the memory allocator is part of the process
Yes. Its code, often from the C library, runs inside your process. It keeps track of which heap blocks are in use and which are free. But the virtual memory itself is granted and protected by the kernel

sneklang being a super-robust programming language toolchain, needs to represent "Tokens" - strings of text that represent sneklang syntax, things like *if*, *else*, and *def* are represented as structs

typedef struct Token {
    char* literal;
    int line;
    int column;
} token_t;

There is no technical difference between these two declarations in C.
token_t* token;

token_t *token;

Both declare token as a pointer to an object of type token_t.

Even this is valid:
token_t * token;

# How does a list or arrays implemented in CPython
Let’s separate the list itself from the objects it points to. In CPython, a list is a C structure with a size, a capacity, and a pointer to a contiguous array of pointers. Those pointers refer to separate Python objects. So for a list containing 10, 20, and 30, the pointer slots sit together, while the integer objects are separate. When you append and there’s no room, CPython grows that pointer array, usually leaving extra capacity for future appends That design also lets one list hold different kinds of objects. A C integer array is different: its actual integer values sit consecutively in memory. Python’s array module is closer to that compact, same-type layout.

In CPython, a list is implemented using a C structure called PyListObject. Internally, it uses a dynamic array of pointers to Python objects.


That common header contains reference-counting information and a pointer to the object's type, ob_type.
After this header, each structure contains its own type-specific fields. A dictionary has fields for managing keys and values, while a Unicode string has fields for its length, hash and character representation.

Because they share the same initial memory layout, CPython can use a generic PyObject* pointer to refer to strings, dictionaries, integers, lists and other Python objects.


When we are embedding structs into structs, then pointers are being stored or the whole struct object is stored
If you write an inner struct directly as a member, the whole inner struct is stored inline, as part of the outer struct. Not a pointer. If you declare the member with a star, then only a pointer is stored there, and the inner struct lives somewhere else. So CPython’s common object header is embedded inline, while a field like the type pointer really is a pointer.