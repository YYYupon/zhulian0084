def goujiaqi(d):
    count = 0
    for i in range(1000, d):
        if rose(i):
            print(i)
            count += 1
    return count

def rose(num):
    digits = [int(d) for d in str(num)]
    total = sum(d**4 for d in digits)
    return total == num


print(goujiaqi(10000))
