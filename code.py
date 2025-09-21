import math,os,random,time

print("hello, world")
print("aditya")

def calc(x,y,z):
 a=x+y*z
 b=(x*y)/z
 c=a+b
 print(c)
 return c

def do_stuff(lst):
 for i in range(len(lst)):
  lst[i]=lst[i]*2
  if lst[i]>10:
   print("Big number",lst[i])
 return lst

def main():
 nums=[1,2,3,4,5]
 result=calc(5,0,0)
 out=do_stuff(nums)
 for i in out:
  print(i)
 name=input("Enter ur name:")
 if name=="aditya":
  print("Hello aditya")
 else: print("Hello someone")
 try:
  f=open("file.txt","r")
  data=f.read()
 except:
  print("Cant open file")
 finally:
  f.close()
 for i in range(10):
  print(random.randint(0,100))
 print(math.sqrt(16))
 
main()

