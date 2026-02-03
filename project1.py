#==============================MINI PROJECT===============================#

veg=['brinjal', 'tomato', 'onion', 'ladysfinger', 'beetroot', 'carrot', 'beans', 'cauliflower', 'banana flower', 'potato', 'capsicum', 'bottle gourd', 'pumpkin', 'garlic', 'ginger']
quantity=[10,20,13,15,18,11,14,12,15,15,10,12,13,14,15]
cost_price=[10,9,15,20,10,15,20,10,20,25,15,10,10,25,20]
sel_price=[20,15,25,30,20,25,30,20,30,35,25,20,20,35,30]

# ======= REPORT ======= #
revenue=0
total_profit=0

# === ITEMIZED PROFIT === #
item_list=[]
qnty_list=[]
profit_list=[]

# === CUSTOMER DETAILS === #
name_list=[]
phone_list=[]
customer_amount=[]
shop_close=0
while True:
    if shop_close==1:
        break
    print('**********APPLICATION INTERFACES**********')
    print('A.Owner view')
    print('B.Customer view')
    print()
    view=input('<==== Select your view(A/B):====>')
    if view=='A':#Owner view
        print('***** Please enter the Name and Password *****')
        name=input(' - > User_name: ')
        pass_word=int(input(' - > Password: '))
        if name=='pragna' and pass_word==1608:
            while True:
                print()
                print(' ----- Goto Following ----- ')
                print('1.View the Inventory')
                print('2.View the Customer Details')
                print('3.Shop Closing')
                print('4.Exit')
                owner_view=int(input(' <===== Select your option(1/2/3/4): '))
                print()
                if owner_view==1: #View inventory
                    print('='*10,'>','INVENTORY','<','='*10)
                    print('Vegetables',' '*4,'Quantity',' ','Cost_price',' ','Selling_price')
                    for data in zip(veg,quantity,cost_price,sel_price):
                        c=len(data[0])
                        s=15-c
                        print(data[0],' ','-',data[1],' ','-',data[2],' ','-',data[3])
                    print()
                    change=input(' <===== Do you have any changes in the INVENTORY (yes/no) =====> ')
                    if change=='yes':
                        while True:
                            print('1.Add new item')
                            print('2.Remove existing item')
                            print('3.Modifing items')
                            change_type=input(' <=== Choose any changing type(1/2/3) ===> ')
                            print()
                            if change_type=='1':
                                while True:
                                    add_item=input('Which item you want to add: ')
                                    if add_item not in veg:
                                        veg.append(add_item)
                                        qty_add=float(input('How much quantity you want to add: '))
                                        quantity.append(qty_add)
                                        cost_add=int(input('What is the cost price: '))
                                        cost_price.append(cost_add)
                                        sel_add=int(input('What is the selling price: '))
                                        sel_price.append(sel_add)
                                        print()
                                        print(' ***** New item',add_item,'is successfully added ***** ')
                                        print()
                                        change=input(' --- Do you want to add any other item(yes/no) --- ')
                                        if change=='no':
                                            break
                                    else:
                                        print(' *** ',add_item,'is already in your items: ')
                                        print(' ***** Adding new items ***** ')
                                        print()
                            elif change_type=='2':
                               while True:
                                   remove_item=input('Which item you want to remove: ')
                                   if remove_item in veg:
                                       remove_idx=veg.index(remove_item)
                                       veg.remove(remove_item)
                                       quantity.remove(quantity[remove_idx])
                                       cost_price.remove(cost_price[remove_idx])
                                       sel_price.remove(sel_price[remove_idx])
                                       print()
                                       print(remove_item,' ***** Removed successfully ***** ')
                                       print()
                                       remv=input(' <--- Do you want to remove any other item(yes/no) ---> ')
                                       if remv=='no':
                                           break
                                   else:
                                    print(remove_item,'is not in your inventory')
                            elif change_type=='3':
                                while True:
                                    modify_item=input('Which item you want to modify: ')
                                    if modify_item in veg:
                                        while True:
                                            print()
                                            print('1.Quantity of item')
                                            print('2.Cost price of the item')
                                            print('3.Selling price of the item')
                                            print()
                                            modify_type=input('Choose any one option(1/2/3):')
                                            modify_idx=veg.index(modify_item)
                                            if modify_type=='1':
                                                mdy_qty=float(input('How much quantity do you want to modify: '))
                                                quantity[modify_idx]=mdy_qty
                                            elif modify_type=='2':
                                                mdy_cost=int(input('How much cost price do you want to modify: '))
                                                cost_price[modify_idx]=mdy_cost
                                            elif modify_type=='3':
                                                mdy_sel=int(input('How much selling price do you want to modify: '))
                                                sel_price[modify_idx]=mdy_sel
                                            else:
                                                print(' ***** Choose the correct modification *****')
                                                continue
                                            print()
                                            print(' ***** Successfully Updated *****')
                                            again=input('Do you want to continue the modification(yes/no): ')
                                            print()
                                            if again=='no':
                                                print(modify_item,'***** MODIFICATION SUCCESSFUL *****')
                                                break
                                        print()
                                        change=input(' <--- Do you have any modification(yes/no): ---> ')
                                        if change=='no':
                                            break
                                else:
                                    print(modify_item,'is not in your inventory')
                        else:
                            print(' ***** Choose the correct type ***** ')
                            print()
                            continue
                        print()
                        other=input(' <=== Do you want to continue the changes(yes/no): ')
                        if other=='no':
                            print()
                            print('*'*10,'~~~ After all changes ~~~','*'*10)
                            print('='*10,'>','INVENTORY','<','='*10)
                            print('Vegetables',' '*4,'Quantity',' ','Cost_price',' ','Sel_price')
                            for data in zip(veg,quantity,cost_price,sel_price):
                                c=len(data[0])
                                s=15-c
                                print(data[0],'-'*s,data[1],' ','-'*6,data[2],' ','-'*6,data[3])
                            print()
                            print(' { { { { { - - THANK YOU - - } } } }')
                            print()
                            break
                elif owner_view==2: #customer details
                    print(' <===== Customer details =====> ')
                    print('Customer_Names',' ','Phone_Numbers',' ','Customers_Amount')
                    for data in zip(name_list,phone_list,customer_amount):
                        c=len(data[0])
                        s=17-c-1
                        print(data[0],'-'*s,' ',data[1],' '*5,'-'*5,data[2])
                    print()
                elif owner_view==3: #Shop close
                    profit_amt=sum(profit_list)
                    total_profit=total_profit+profit_amt
                    print()
                    print(' ******* REPORT *******')
                    print('1.Today total revenue is: ',revenue)
                    print('2.Today cost you invest is: ',revenue-total_profit)
                    print('3.Today total profit is: ',total_profit)
                    print()
                    print(' ~~~~~~~ ITEMIZED PROFIT ~~~~~~~ ')
                    for data in zip(item_list,qnty_list,profit_list):
                        c=len(data[0])
                        s=15-c-2
                        print(data[0],' '*s,'---',data[1],'kgs','---',data[2],'rupees')
                    print()
                    print(' # # # # # REMAINING ITEMS # # # # # ')
                    print()
                    print('Vegetables',' '*4,'Quantity')
                    for data in zip(veg,quantity):
                        c=len(data[0])
                        s=15-c
                        print(data[0],'-'*s,data[1],'kgs')
                    print()
                    print(' ! ! ! ! ! NOW THE SHOP WILL BE CLOSED ! ! ! ! !')
                    shop_close=1
                    break
                elif owner_view==4:
                    print(' * * * * * YOU ARE EXITED * * * * * ')
                    print()
                    break
                else:
                    print(' < - - - Choose correct option - - - > ')
        else:
            print()
            print(' Invalid user_name and password ')
    elif view=='B': #Customer
        cus_order=[]
        order_qnty=[]
        cus_amt=[]
        while True:
            print()
            print('1.Add items into cart')
            print('2.View the cart')
            print('3.Remove items from the cart')
            print('4.Modifing items in the cart')
            print('5.Billing')
            print('6.Exit')
            print()
            cus=input(' Choose any one option(1/2/3/4/5/6): ')
            print()
            if cus=='1':
                while True:
                    print(' ~ ~ ~ ~ ~ OUR PRODUCTS ~ ~ ~ ~ ~ ')
                    for data in zip(veg):
                        print(data[0])
                    print()
                    item=input('Which item do you want: ')
                    if item in veg:
                        quat=float(input('How many kgs do you want: '))
                        print()
                        idx=veg.index(item)
                        if quat<=quantity[idx]:
                            amount=quat*sel_price[idx] #selling price
                            cus_order.append(item)
                            order_qnty.append(quat)
                            cus_amt.append(amount)
                            print(' * * *{ { Item',item,'will added into your cart } } * * * ')
                            quantity[idx]=quantity[idx]-quat
                            print()
                        else:
                            print(' SORRY ',quat,'OUT OF STOCK ')
                            print(' Available quantity is: ',quantity[idx])
                    else:
                        print(item,'is not available')
                        print('Please try another item')
                        continue
                shop_agn=input(' < - - - Do you want to continue shoping(yes/no): ')
                if shop_agn=='no':
                    print()
                    break
            elif cus=='2': #view cart
                print(' ~ ~ ~ ~ ~ YOUR CART ~ ~ ~ ~ ~ ')
                for data in zip(cus_order,order_qnty,cus_amt):
                    c=len(data[0])
                    s=15-c
                    print(data[0],' '*s,' - - ',data[1], 'kgs','-'*3,data[2],'rupees')
                print()
            elif cus=='3': #remove items
                cart_item=input('which item do you want remove from the cart: ')
                if cart_item in cus_order:
                    rmo_idx=cus_order.index(cart_item)
                    quant=order_qnty[rmo_idx]
                    mai_idx=veg.index(cart_item)
                    quantity[mai_idx]=quantity[mai_idx]+quant
                    cus_order.remove(cart_item)
                    order_qnty.remove(order_qnty[rmo_idx])
                    cus_amt.remove(cus_amt[rmo_idx])
                    print(' * * * Item { ',cart_itm,'} is successfully removed into cart * * * ')
                else:
                    print(cart_item,'is not in your cart')
                print()
            elif cus=='4': #modify item
                mfy_item=input('which item you can modify: ')
                if mfy_item in cus_order:
                    i_idx=cus_order.index(mfy_item)
                    main_idx=veg.index(mfy_item)
                    m_qnty=float(input('How much quantity you want to change: '))
                    quantity[main_idx]=quantity[main_idx]+order_qnty[i_idx]
                    if m_qnty<=quantity[main_idx]:
                        order_qnty[i_idx]=m_qnty
                        cus_amt[i_idx]=m_qnty*sel_price[main_idx]
                        quantity[main_idx]=quantity[main_idx]-m_qnty
                        print(' * * * Item {',mfy_item, '} is successfully modified in your cart * * * ')
                    else:
                        print(' SORRY ',m_qty,'is not available')
                        print(' Available quantity is: ',quantity[main_idx])
                else:
                   print(mfy_item, ' is not in your cart')
            elif cus=='5': #Billing
                total_amt=sum(cus_amt)
                revenue=revenue+total_amt
                # ITEMISED PROFIT
                for item in cus_order:
                    indx=cus_order.index(item)
                    cost_idx=veg.index(item)
                    item_cost=order_qnty[indx]*cost_price[cost_idx]
                    item_profit=cus_amt[indx]-item_cost # item profit
                    if item not in item_list:
                        item_list.append(item)
                        qnty_list.append(order_qnty[indx])
                        profit_list.append(item_profit)
                    else:
                        item_ind=item_list.index(item)
                        qnty_list[item_ind]=qnty_list[item_ind]+order_qnty[indx]
                        profit_list[item_ind]=profit_list[item_ind]+item_profit
            cus_name=input(' PLEASE ENTER YOUR NAME: ')
            while True:
                cus_phone=input(' Enter your phone number: ')
                if len(cus_phone)==10:
                    if cus_phone[0]=='9'  or cus_phone[0]=='8' or cus_phone[0]=='7' or cus_phone[0]=='6':
                        break
                    else:
                        print(' * * * Please enter correct phone number: * * * ')
                else:
                    print(' ~ ~ ~ Please enter correct denomination phone number: ~ ~ ~ ')
            name_list.append(cus_name)
            phone_list.append(cus_phone)
            cus_amt.append(total_amt)
            print()
            print(' < - - - - - FINAL BILL - - - - - > ')
            for data in zip(cus_order,order_qnty,cus_amt):
                c=len(data[0])
                s=15-c
                print(data[0],' '*s,' - - - ',data[1],'kgs','-'*3,data[2],'rupees')
            print(' * * * * * Total amount you have to pay: { { ',total_amt,'} } rupees only')
            print()
            print(' ~ ~ ~ ~ ~  PAYMENT METHOD ~ ~ ~ ~ ~')
            print('1.Cash')
            print('2.Card')
            print('3.Scanner (phonepay/Googlepay)')
            p_method=input(' Goto any one option(1/2/3): ')
            print(' * * * PAYMENT COMPLETED * * * ')
            print(' < - - - Please collect the Bill - - - > ')
            print()
            print(' < = = = THANK YOU ', '&' , ' VISIT AGAIN = = = > ')
            print()
            break
    elif cus=='6':
              print(' EXITED ')
              print(' * * * * * THANK YOU ' , '&' , 'VISIT AGAIN * * * * *')
              break
    else:
            print('Choose correct option')
else:
        print(' Invalid option choose correct one ')
