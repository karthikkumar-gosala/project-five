n=int(input("enter no of weights"))
weights=[0]*n
for i in range(n):
    weights[i]=int(input("enter the weight"))
print("The entered weights :",weights)
invalid_weights = []
very_light_weights = []
normal_weights = []
heavy_weights = []
overweights = []

for k in weights:
    if k < 0:
        invalid_weights.append(k)
    elif k <= 5:
        very_light_weights.append(k)
    elif  k <= 25:
        normal_weights.append(k)
    elif k <= 60:
        heavy_weights.append(k)
    else :
        overweights.append(k)

valid_count = len(very_light_weights)+len(normal_weights)+len(heavy_weights)+len(overweights)

name = input("Enter your name: ")
l = 0
for i in name:
    if i == '':
        continue
    else:
        l += 1
if name[-1] == ' ':
    l = l-1
pli = l%3

if pli == 0 :
    effected = len(overweights)
    invalid_weights = invalid_weights + overweights
    overweights = []
elif pli == 1 :
    effected = len(very_light_weights)
    very_light_weights = []
else :
    effected = len(overweights) + len(very_light_weights) + len(invalid_weights)
    overweights = []
    very_light_weights = []
    invalid_weights = []

print("The valid count is: ", valid_count)
print("The effected count is: ", effected)
print("the length of the name without spaces is :",l)
print("the pli is: ", pli)

print("*** THE FINAL CATEGORIZED LISTS ARE ***")
print("The invalid weights are ", invalid_weights)
print("very light loads are :",very_light_weights)
print("Normal loads are :",normal_weights)
print("Heavy loads are :",heavy_weights)
print("The overweights are ", overweights)
