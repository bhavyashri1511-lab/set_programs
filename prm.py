a=[1,4,2,4,3]
print(set(a))
b="apple orange banana grape apple"
print(len(set(b.split())))
c={1,2,3}
d={3,4,5}
print(c&d)
s="apple"
e=('a','e','i','o','u')
for i in s:
    if i in e:
        print(i,end=" ")
s1="apple"
s2=set(s1)
if len(s1)==len(s2):
    print("\nNo duplicate characters")
else:
    print("\nDuplicate characters found")
f={1,2,3,4,5,7,9}
for i in range(1,11):
    if i not in f:
        print(i,end=" ")
g=[1,2,3,5,2,3]
q=set()
n=False
for i in g:
    if i in q:
        print("\nrepested element is:",i)
        n=True
        break
    else:
        q.add(i)
if not n:
    print("\nNo repeated elements found")
w="qwertyuiopasdfg hjklz xcvbnm"
j=set(w.replace(" ",""))
if (len(j)==26):
    print("\npangram")
else: 
    print("\nnot pragram")
if len(set(w) & set("abcdefghijklmnopqrstuvwxyz")) == 26:
    print("\npangram")
seta={10,20,30,40}
setb={30,40,50,60}
seta.add(70)
setb.update([80,90])
print(seta)
seta.remove(20)
seta.discard(100)
setc=seta.copy() 
setb.pop()
print(setb)
print(seta|setb)
print(seta&setb)
print(seta-setb)
print(seta^setb)
l={20,13}
p={12,4,43,20,13}
print(l.issubset(p))
print(p.issuperset(l))
print(seta.isdisjoint(setb))
seta.clear()
print(len(seta))
print(setc)