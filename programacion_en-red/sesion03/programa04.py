ip = "148.223.16.89"
cadenas = ip.split(".")
print(cadenas)

for octetos in cadenas:
    print(octetos)

etc_passwd = "proxy:x:13:13:proxy:/bin:/usr/sbin/nologinproxy:x:13:13:proxy:/bin:/usr/sbin/nologin"
tokens = etc_passwd.split(":")
print(f"El usuario {tokens[0]} usa el shell {tokens[-1]}")

