from time import sleep

GEN_COUNT = 1


def count_to_10(n=1):
    count_to = 10
    count = n

    global GEN_COUNT
    print(f"Conteo {GEN_COUNT}: \n")
    while count < count_to + 1:
        sleep(1)
        print(f"{count}")
        if count == count_to:
            print("\n")
            sleep(1)
        count += 1
    GEN_COUNT += 1


while True:
    count_to_10(1)
