

def print_num(num):
   if num <= 0:
      print("all done")
      return
   print(num)
   num-=1
   print_num(num)


print_num(5)  


def sum_range(n):
    if n==1:
      return 1
    return n + sum_range(n-1)

print(sum_range(3))   

print("factorial function  ")
def simple_factorial(n):
    total = 1
    for i in range(n,0,-1):
      total=total*i
    print(total)
simple_factorial(5)  

def factorial(n):
    if n == 1:
       return 1
    return n*factorial(n-1)

print(factorial(5))


print("Collect odd values")


def collect_odd_vlues(arr):
   collect_odd = []
   def helper(helperinput):
      if len(helperinput) == 0:
         return 
      if helperinput[0]%2!=0:
         collect_odd.append(helperinput[0])
      helper(helperinput[1:])
   

   
   helper(arr)
   return collect_odd

print(collect_odd_vlues([1,2,3,4,5,6,7]))     
      
      
