# sprial matrix
n=int(input("enter a number:"))
size=(2*n)-1
for i in range(size):
 stars=""
 for j in range(size):
     min_val=min(i,j)
     max_val=max(i,j)
     f1=n-min_val
     f2=n+max_val-(size-1)
     pick=max(f1,f2)
     stars=stars+" "+str(pick)
 print(stars)

# fibonaci series
a=0
b=1
for i in range(10):
    print(a,end=" ")
    c=a+b
    a=b
    b=c

# reverse a number
n=int(input("enter a number:"))
rev=0
while n>0:
    digits=n%10
    rev=rev*10+digits
    n=n//10
print(rev)

# reverse a string
s="hello"
rev=""
for ch in s:
    rev=ch+rev
print(rev)

# move all zeroes to end
a=[1,0,2,0,3,0,0,0,5,0,6,0,7]
l=0
r=0
n=len(a)
while r<n:
    if a[r]==0:
        r+=1
    else:
        a[l],a[r]=a[r],a[l]
        l+=1
        r+=1
print(a)

# Check palindrome number
word="level"
rev=""
for ch in word:
    rev=ch+rev
print(rev)
if rev ==word:
    print("this is palindrome")
else:
    print("this is not palindrome")

# armstrong
num=153
k=len(str(num))
temp=num
total=0
while temp>0:
    total+=(temp%10)**k
    temp//=10
print(total)
if total==num:
    print("this an armstrong number")
else:
    print("this is not armstrong number")

# anagram
s1="silent"
s2="listen"
freq1={}
for i in s1:
  if i in freq1:
      freq1[i]+=1
  else:
      freq1[i]=1
print(freq1)
freq2={}
for i in s2:
  if i in freq2:
      freq2[i]+=1
  else:
      freq2[i]=1
print(freq2)
if freq1==freq2:
    print("anagram")
else:
    print("not anagram")


# Find largest and second largest and third largest  brute force
a=[2,4,98,76,54,90,34]  
max=-100000000
for val in a:
  if val>max:
    max=val
print(max)
sec_max=-1000000000
for val in a:
    if val>sec_max and val<max:
        sec_max=val
print(sec_max)
third_max=-1000000000
for val in a:
    if val>third_max and val<sec_max:
        third_max=val
print(third_max)

# min
a=[-9,-8,-5,-20,3,4,7,8,9]
min=100000000
for val in a:
  if val<min:
    min=val
print(min)
sec_min=1000000000
for val in a:
    if val<sec_min and val>min:
        sec_min=val
print(sec_min)
third_min=1000000000
for val in a:
    if val<third_min and val>sec_min:
        third_min=val
print(third_min)


# unique and duplicate
a=[1,2,3,5,3,21,6,7,8,7,8,5,7]
d={}
for each in a:
  if (d.get(each)):
      d[each]+=1
  else:
      d[each]=1
print(d)
uniq=[]
dup=[]
for key,val in d.items():
    if val==1:
        uniq.append(key)
    else:
        dup.append(key)
print("unique",uniq)
print("duplicate",dup)

# pattern
n=4
for i in range(4):
    stars=""
    for j in range(1+i):
        if (i+j)%2==0:
          print(1,end="")
        else:
          print(0,end="")
    print()


# two sum
a=[4,5,2,3,3,1]
target=9
for i in range(len(a)-1):
 for j in range(i+1,len(a)):
  if a[i]+a[j]==target:
    print(a[i],a[j])

# prime num
n=int(input("enter num"))
if n<=1:
    print("not prime")
else:
    for i in range(2,n):
      if n%i==0:
         print("not prime")
         break
      else:
         print("prime")

# linear search
a=[30,10,50,20,40]
t=20
for i in a:
    if (i==t):
        print("item found")
        break
    else:
        print("item not found")
 
# binary search
a=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25]
r=len(a)-1
l=0
t=20
while (r>=1):
    mid=(l+r)//2
    if a[mid]==t:
        print("item found",mid)
        break
    elif a[mid]>t:
        r=mid-1
    elif a[mid]<t:
        l=mid+1

# sortings bubble sort
a=[2,12,3,4,9,8,7,6]
n=len(a)
is_swap=True
while is_swap:
    is_swap=False
    for i in range(n-1):
        if a[i]>a[i+1]:
          is_swap=True
          a[i],a[i+1]=a[i+1],a[i]
print(a)

# selection sort work,
a=[2,4,9,5,6,8]
for i in range(len(a)):
    cur_min_ind=i
    for j in range(i+1,len(a)):
        if a[j]<a[cur_min_ind]:
            cur_min_ind=j
    a[i],a[cur_min_ind]=a[cur_min_ind],a[i]
print(a)

# list comprehesion
l=[1,2,3,4,5,6,7,8,9,10]
even_val=[each for each in l if each%2==0]
print(even_val)
l=[1,2,3,4,5,6,7,8,9,10]
odd_val=[each for each in l if each%2==1]
print(odd_val)

a = [10, -5, 20, -8, 0, 15, -3, 7]
pos_val=[x for x in a if x>0]
neg_val=[x for x in a if x<0]
print(pos_val)
print(neg_val)


# Find Squares and Cubes Given a list of numbers, create two separate lists:

a = [1, 2, 3, 4, 5, 6]
cubes=[i**3 for i in a]
squares=[i**2 for i in a]
print(cubes)
print(squares)

# Q5. Filter Numbers Divisible by Both 3 and 5 Given a list of numbers, create a new list containing numbers that are divisible by both 3 and 5.
a = [10, 15, 20, 30, 45, 50, 60, 75, 90]
new_list=[x for x in a if x%3==0 and x%5==0]
print(new_list)

# using list prime number
a=[2,5,4,7,6,9,10,13,17,18]
s=[i for i in range(2,20) if not[j for j in range(2,i)if i%j==0]]
print(s)





