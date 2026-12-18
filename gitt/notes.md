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

These inodes are htemselves stored somewhere(we'll call taht inode store). The exact shape of the inode store is decided by the file system implementation.

What's consistent is that whatever the structure is, it's indexable by number, and that index is inode number



The name is not even the property of file to begin with. It's just a row in some directory that happens to reference it



















































































### Directories are tables
# Git
Git is Content adressable file system
