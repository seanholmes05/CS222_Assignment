def main():
    people = int(input("Please enter the amount of people that will attend: "))
    dog_division = int(input("Enter the amount of hotdogs each person will be given:  "))

    hotdog_per_package = 10
    buns_per_package = 8

    total_dogs = people * dog_division

    hotdog_package = (total_dogs + hotdog_per_package -1) // hotdog_per_package
    buns_package = (total_dogs + buns_per_package -1) //  buns_per_package

    leftover_dogs = hotdog_package * hotdog_per_package - total_dogs
    leftover_buns = buns_package * buns_per_package - total_dogs

    print(f"Min Pakcages of hot dogs needed: {hotdog_package}")
    print(f"Min packages of buns required: {buns_package}")
    print(f"Hot dogs leftover: {leftover_dogs}")
    print(f"Buns leftover {leftover_buns}")


if __name__ == "__main__":
    main()

