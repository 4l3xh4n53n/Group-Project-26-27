from datetime import datetime # Importing initial date time module for time / date stamps. 

#Authorised development card
dev_card = "0007431890" #This is the master card / dev card with permanant access for testing. 

# Check whether the card is authorised. 
def authenticate(card):

    #Get the current date and time

    date = datetime.now().strftime("%d/%m/%Y")
    time = datetime.now().strftime("%H:%M:%S")

    print("Date:", date)
    print("Date:", time)
    print ("Card scanned:", card)

    # Approve or decline access
    if card == dev_card:
        print ("User: Dev")
        print ("Access Approved")

    else:
        print("User: Unknown")
        print("Access Declined")

    print("--------------------------")
    
