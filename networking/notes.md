Getting to a server in localhost

*A socket is just a door from an app into the kernel*, one for each conversation. 
Eg. chrome's socket

HTTP request is made first by browser(just made)

Inside the kernel, two pieces of network code wrap the request.
1. (WHICH PROGRAM) TCP puts a small header in front with two port numbers, one the kernel pickedd for thr browser and 8000
2. (WHICH MACHINE) Then IP puts its own header in frony of that with 2 addresses, from 127.0.0.1 to 127.0.0.1(we'll open both headers up later). They live in kernel, in software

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

*wifi driver* is a small program that runs the wifi chip. It wraps the packet(coming from terminal after getting the TCP and IP header) in a frame with a 14 byte header infront and a 4 byte check in the end

#### packet vs frame
packet carries addresses of two end of the whole trip
Frame carries addresses for just one hop. From this machine to the next one on the wifi, the router. The 4 byte check at the end lets the router spot bits that got damaged on the way

The phone computes a number from every byte of the frame. The router computes it again, and if the two don't match, the frame is thrown away.

Those two frame addresses are known as MAC addresses

*MAC address is just the network chip's own name tag on its local network.* it's 48 bits long, written as 6 pairs of hexadecimal gigits, which counts from 0-9 and a-f. MAC addresses are primarily assigned by device manufacturers. first half tells which company amde it, softwares still can change the address though

Everything on same wifi hears every frame. Each chip keeps only thr frames with it's own mac address and ignores the rest. Normally that is. nothing stops a chip from keeping them and soon we'll meet a stranger who does.

So the IP address says where the order ends up, and the mac address says which chip picks it up next

Next the driver drops the frame into a ring of slots in memory(kernel) called the transmit ring and gets straight abck to work. The ring lets the kernel and the radio each work at their own speed

Then the *wifi firmware*, a small program on wifi chip takes the frames out of the ring one at a time whenever the radio is free. The wifi chip is the machine's network card,*NIC*(Network interface card). It turns the frames into bits(231 x 8 = 1848 bits) and it's antenna sends them out as radio waves to the router. So the link layr is part software and part chip. The driver is software in the kernel, the firmware is small program on the chip


TCP is a protocol—a shared rulebook. It’s normally implemented in the operating system on both the client and the server. Each side keeps state for its half of the connection and they cooperate: numbering bytes, acknowledging data, and retransmitting when needed. Your application talks to its local TCP through a socket. Routers just forward packets; they don’t run your TCP connection

Say someone is connected to a wifi with no password. Radio doesn't stay on one table. Every laptop in the cafe can pick up every frame Ben's phone send


Three attacks are possible
1. eavesdrop : Stranger can read the order
2. tamper : He can change the informaion of the packet
3. forge: He can pretend to be the server which we are talking to

This is called man in the middle attack
The fix is TLS(Transport Layer Security)
An encrypted data which can only be opened by client and server.

As far as TCP, IP and ethernet are concerned, they don't know the information is encrypted. And ofcourse their own information is not encrypted. They are only shipping the encrypted payload

Don't think of it as related to HTTP, its a cryptographic protocol that sits on top of TCP and can be used for anything. Many inter application communication takes place over TLS and won't go anywhere near HTTP messages

We have to agree on encyption algorithm which will be used

What cyphers
secret key
Authentication

For asymmetric encryption, a key pair is required say key A and key B.

One should not be able to guess key B from key A and vice versa. A message encyrpted from key A will *ONLY* be decrypted from message B.

Let 2 person Alice and Bob want to communicate. THey both have their Pubic and private keys.

*If alice encrypts the message with Bob's public key and then again with His own private key, then Bob can be certain that the message jas been sent by Alice and no one else could read it.*

Just now the problem got shifted, what if Alice has the attacker's public key...lol
If it happens then every single communication is going through the attacker

The solution is Signed certificates. THere is a third party vouching for the set of the public keys we are exchanging

Servers send their public key off to Certificate Auhtority over a connection which they know is secure


The certificate authority then signs it by their own private key

Our browser/devise trusts these Certificate authorities

If we can get Certificate authorities to fraudulently sign keys, then all the people/browser who trust them are out of luck. Or even more if they steal these Certificate authorities private key, then attackers can do damage even without the CA knowing about it.

If an attacker can get an exrta entry in Certificate authorities our browser trust, they can generate new keys on the fly and every single connection would be intercepted

Usually, DNS happens first. It turns a name like example dot com into an IP address. Then your browser connects there and starts TLS. TLS checks the certificate against the original site name, not just the IP. So even if DNS is tricked into giving a wrong IP, HTTPS should fail unless the attacker also has a valid certificate for that name. Separately, DNS itself can be encrypted using TLS, like DNS over TLS.

n modern TLS, both sides exchange temporary public values and each independently calculates the same shared secret. The certificate and handshake signature prove you’re doing that exchange with the real server. Then both derive the same symmetric keys, without sending those keys over the network. Those keys then protect the HTTP requests and responses.