def menu():
    b=False
    dosa=0
    idly=0
    parota=0
    biriyani=0
    sambar=0
    curdrice=0
    tomatorice=0
    vegpulav=0
    total_price=0
    while b==False:
        ord=input("enter a food:(menu={'dosa':30,'idly':10,'parota':20,'biriyani':100,'sambar':50,'thayir':30,'tomatorice':40,'vegpulav':60,'exit'})")
        if ord=="dosa":
            count=int(input("Enter a count:"))
            dosa=count*30
            print(dosa)
            n=input("do you want more?")
            if n=="yes":
                pass
            else:
                total_price=dosa+idly+parota+biriyani+sambar+curdrice+tomatorice+vegpulav+total_price
                print(f"total_price {total_price}")
                b=True
                print(total_price)
                
        elif ord=="idly":
            count=int(input("Enter a count:"))
            idly=count*10
            print(idly)
            n=input("do you want more?")
            if n=="yes":
                pass
            else:
                total_price=dosa+idly+parota+biriyani+sambar+curdrice+tomatorice+vegpulav+total_price
                print(f"total_price {total_price}")
                b=True
                print(total_price)
               
        elif ord=="parota":
            count=int(input("Enter a count:"))
            parota=count*20
            print(parota)
            n=input("do you want more?")
            if n=="yes":
                pass
            else:
                total_price=dosa+idly+parota+biriyani+sambar+curdrice+tomatorice+vegpulav+total_price
                print(f"total_price {total_price}")
                b=True
                print(total_price)
               
        elif ord=="biriyani":
            count=int(input("Enter a count:"))
            biriyani=count*100
            print(biriyani)
            n=input("do you want more?")
            if n=="yes":
                pass
            else:
                total_price=dosa+idly+parota+biriyani+sambar+curdrice+tomatorice+vegpulav+total_price
                print(f"total_price {total_price}")
                b=True
                print(total_price)
                
        elif ord=="sambar":
            count=int(input("Enter a count:"))
            sambar=count*50
            print(sambar)
            n=input("do you want more?")
            if n=="yes":
                pass
            else:
                total_price=dosa+idly+parota+biriyani+sambar+curdrice+tomatorice+vegpulav+total_price
                print(f"total_price {total_price}")
                b=True
                print(total_price)
                
        elif ord=="curdrice":
            count=int(input("Enter a count:"))
            curdrice=count*30
            print(curdrice)
            n=input("do you want more?")
            if n=="yes":
                pass
            else:
                total_price=dosa+idly+parota+biriyani+sambar+curdrice+tomatorice+vegpulav+total_price
                print(f"total_price {total_price}")
                b=True
                print(total_price)
                
        elif ord=="tomatorice":
            count=int(input("Enter a count:"))
            tomatorice=count*40
            print(tomatorice)
            n=input("do you want more?")
            if n=="yes":
                pass
            else:
                total_price=dosa+idly+parota+biriyani+sambar+curdrice+tomatorice+vegpulav+total_price
                print(f"total_price {total_price}")
                b=True
                
                
        elif ord=="vegpulav":
            count=int(input("Enter a count:"))
            vegpulav=count*60
            print(vegpulav)
            n=input("do you want more?")
            if n=="yes":
                pass
            else:
                total_price=dosa+idly+parota+biriyani+sambar+curdrice+tomatorice+vegpulav+total_price
                print(f"total_price {total_price}")
                b=True
               
        elif ord=="exit":
            total_price=dosa+idly+parota+biriyani+sambar+curdrice+tomatorice+vegpulav+total_price
            print(f"total_price {total_price}")
            b=True
        else:
            pass
    if b==True:
        print("Thank you")
    else:
        print("do you want more?")
menu()

