from time import sleep

def count_to_10(n=1):
    count_to = 10
    count = n
    print("Contando...")
    while count < count_to + 1:
        sleep(1)
        print(count)
        count+=1


count_to_10(1)


