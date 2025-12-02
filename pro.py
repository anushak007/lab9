
def pro_details(name,id,quan,pri):
    result=(
        f"Product name    :  {name}\n" 
        f"Product ID      :  {id}\n"
        f"Quantity        :  {quan}\n"
        f"Price           :  {pri}"
    )
    return result
if __name__=="__main__":
    name = "Galaxy A34 5G FD4A"
    id = 19853622
    quan = 1
    pri = 25000
    print(pro_details(name,id,quan,pri))