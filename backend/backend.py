def calculate_discounted_price(price, discount):
    final_price = price - (price * discount)
    return round(final_price, 2)

def main():
    products = [
        ("phone", 1500, 10),
        ("headphones", 300, 5),
        ("labtob", 3500, 15),
        ("keyboread", 200, 8),
        ("mouse", 100, 7),
    ]
    print("The  online store ")
    print("The aVialvble products:\n")

    for idx, (name, price, discount) in enumerate(products, start=1):
        print(f"{idx}. {name} - price: {price} S.R")

    while True:
        choice = input("pack the product\n: ")

        if not choice.isdigit():
            print("put the Right number.")
            continue
        choice = int(choice)

        if 1 <= choice <= len(products):
            name, price, discount = products[choice - 1]

            final = calculate_discounted_price(price, discount)

            print(" done\n")
            print(f" the product: {name}")
            print(f" the price before desccount: {price} S.r")
            print(f" he price after discoount {final} S.r\n")
            break
        else:
            print("not found number try agian")

if __name__ == "__main__":
    main()


# the projcet made PY Mohammed Ali -155521