item_price=750
quantity=4
discount=10
delivery=50
total_price=item_price*quantity
discount_amount=(discount/100)*total_price
price_after_discout=total_price-discount
if price_after_discout<2000:
    final_price=price_after_discout+delivery
else:
    final_price=price_after_discout
    print("total_price_before_discount:",total_price)
    print("price_after_discount:",price_after_discout)
    print("final_payable_amount:",final_price)