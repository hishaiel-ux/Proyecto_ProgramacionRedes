import os

pid = os.getpid()
chdir = os.chdir("/")
ls = os.listdir()

print (pid)
print (ls)


for arch in ls :
    print(arch)
    