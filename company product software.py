print("hellow sir welcom to xyz:s company software for ordering please  enter your information ")
name=input("please enter your name here : ")
city=input("entetr your city name here : ")
add=input("enter you full addres where you want products to be delivered")
date=input("on what date you want these products to be delivered")
product=int(input("enter product number you want \n1. surfexcel\n2. dove shampoo\n3. life boy soap\n4. colgate toothpaste"))
surfq={
    "10pkr":5788,
    "20pkr":65757,
    '30pkr':9000
}
doveq={
    "20pkr":6777,
    "450pkr":3663,
}
lifeq={
    "80pkr":88780,
    "150pkr":9365
}
colgateq={
    "100pkr":9393,
    "400pkr":4569
}
if (city== "karachi" or city=="ISLAMABAD" or city=="LAHORE"):
    if (product ==1 or product==2 or product==3 or product==4 ):
        if(product==1):
            print(f"you selected surfexcel")
            priceunit=input("which price unit do you want ?\n avalable price units :\n10pkr\n20pkr\n30pkr")
            Q=input(f"how much quantity of {priceunit} surfexcel  you want \nvalable stock:{surfq[priceunit]-2000}")
            if Q > surfq[priceunit]:
                print("your requested quantity is greater then stock please restart the programe ")
            price=10*Q
            print(f"the price of your requested  quantity of surfexcel is {price}")
            accept=input("do you want to confirm your order  if you want to redo it you can write redo?\n1. yes\n2. no\nredo")
            if (accept=="yes"):
                print(f"your order is confirmed and will be delivered on {date} to your address {add} \nthank you for ordering from xyz:s company")
            else:
                print("your order is not confirmed please restart the programe to redo your order")
        if product==2:
            print("you selected dove shampoo")
            priceunit=input("which price unit do you want ?\n avalable price units :\n20pkr\n450pkr")
            Q=input(f"how much quantity of {priceunit} dove shampoo  you want \nvalable stock:{doveq[priceunit]-2000}")
            if Q > doveq[priceunit]:
                print("your requested quantity is greater then stock please restart the programe ")
            price=20*Q
            print(f"the total paybale of your requested  quantity of dove shampoo is {price}")
            accept=input("do you want to confirm your order  if you want to redo it you can write redo?\n1. yes\n2. no\nredo")
            if (accept=="yes"):
                print(f"your order is confirmed and will be delivered on {date} to your address {add} \nthank you for ordering from xyz:s company")
            else:
                print("your order is not confirmed please restart the programe to redo your order")
        if product==3:
            print("you selected life boy soap")
            priceunit=input("which price unit do you want ?\n avalable price units :\n80pkr\n150pkr")
            Q=input(f"how much quantity of {priceunit} life boy soap  you want \nvalable stock:{lifeq[priceunit]-2000}")
            if Q > lifeq[priceunit]:
                print("your requested quantity is greater then stock please restart the programe ")
            price=80*Q
            print(f"the total paybale of your requested  quantity of life boy soap is {price}")
            accept=input("do you want to confirm your order  if you want to redo it you can write redo?\n1. yes\n2. no\nredo")
            if (accept=="yes"):
                print(f"your order is confirmed and will be delivered on {date} to your address {add} \nthank you for ordering from xyz:s company")
            else:
                print("your order is not confirmed please restart the programe to redo your order")
        if product==4:
            print("you selected colgate toothpaste")
            priceunit=input("which price unit do you want ?\n avalable price units :\n100pkr\n400pkr")
            Q=input(f"how much quantity of {priceunit} colgate toothpaste  you want \nvalable stock:{colgateq[priceunit]-2000}")
            if Q > colgateq[priceunit]:
                print("your requested quantity is greater then stock please restart the programe ")
            price=100*Q
            print(f"the total paybale of your requested  quantity of colgate toothpaste is {price}")
            accept=input("do you want to confirm your order  if you want to redo it you can write redo?\n1. yes\n2. no\nredo")
            if (accept=="yes"):
                print(f"your order is confirmed and will be delivered on {date} to your address {add} \nthank you for ordering from xyz:s company")
            else:
                print("your order is not confirmed please restart the programe to redo your order")
    else:
        print("invalid input please select a given product key")
else:
    print("sorry we are not delivering in your city please select another city")



# if(product ==1 or product==2 or product or):
#     print("h")
