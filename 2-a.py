# Test Case:
# 1. Created parking lot with 2 Bike, 2 Compact, 2 Regular,
#    2 Accessible and 2 EV slots.
# 2. Successfully allocated two bikes to B1 and B2.
# 3. Displayed available slots (B1 and B2 excluded).
# 4. Displayed parking status (2 occupied, 8 available, 20% occupancy).
# 5. Released vehicle MH12ST12 from B1 successfully.
# 6. Verified updated status (1 occupied, 9 available, 10% occupancy).
# 7. Displayed available slots again (B1 available).

def create_parking_lot():
    parking_lot=[]
    slot_types={
        "B":"Bike",
        "C":"Compact",
        "R":"Regular",
        "A":"Accessible",
        "E":"Ev"
    }
    for prefix,type in slot_types.items():
        cnt=int(input(f"Enter no of {type} slots : "))
        for i in range(1,cnt+1):
            slot={
                "id":prefix+str(i),
                "type":type,
                "occupied":False,
                "vehicle_no":None
            }
            #take input as 2,3,2,3,2
            parking_lot.append(slot)
    return parking_lot

def display_available(parking_lot):
    flag=False
    print("---Available Parking Slots---")
    for slot in parking_lot:
        if not slot['occupied']:
            print(slot["id"],"-",slot["type"])
            flag=True

    if not flag:
        print("No parking slots available!!!")

#2 test case 
def suitable_slot(parking_lot,vehicle_type):
    requirements={
        'bike':['Bike'],
        'car':['Compact','Regular'],
        'ev':['Ev'],
        'accessible':['Accessible']
    }
    if vehicle_type not in requirements:
        return None
    for required_type in requirements[vehicle_type]:
        for slot in parking_lot:
            if slot['type']==required_type and not slot['occupied']:
                return slot
    return None



def allocate_slot(parking_lot,vehicle_type,vehicle_no,permit):
    for slot in parking_lot:
        if slot['vehicle_no']==vehicle_no:
            print("parking slot is already parked")
            return 
    if vehicle_type=='accessible' and not permit:
        print('valid permit is required!!!')
        return
    
    slot=suitable_slot(parking_lot,vehicle_type)

    if slot is not None:
        slot['occupied']=True
        slot['vehicle_no']=vehicle_no
        print('Vehicle parked successfully at ',slot['id'])
        print('Vehicle type :',vehicle_type)
        print('Vehicle no :',vehicle_no)

    else:
        print('No suitable parking slot available!!!')

#test case 3
def release_parking_slot(parking_lot,vehicle_no):
    for slot in parking_lot:
        if slot['vehicle_no']==vehicle_no and slot['occupied']:
            slot['occupied']=False
            slot['vehicle_no']=None
            print('Parking slot release successfully with slot id :',slot['id'],"vehicle no",slot['vehicle_no'])
            return 
    
    print('vehicle not found in the parking slot!!!')

#test case 4
def display_status(parking_lot):
    total=len(parking_lot)
    occupied=0
    print('-------Parking Status--------')
    for slot in parking_lot:
        if slot['occupied']:
            occupied+=1
            status='occupied'
        else:
            status='available'
        
        print(slot['id'],"|",slot['type'],"|",status,"|",slot['vehicle_no'])

    print('Total available slots ',total,'total occupied :',occupied)
    eff=(occupied/total)*100
    print('Percentage occupied : ',round(eff,2),"%")


def main():
    parking_lot=create_parking_lot()
    while True:
     
        print("-----Main Menu-------")
        print("1.To display available parking slots")
        print("2.To allocate parking slot")
        print("3.To release parking slot")
        print("4.To display parking status")
        print("5.To exit")

        ch=int(input("Enter ur choice: "))

        if ch==1:
            display_available(parking_lot)

        elif ch==2:
            vehicle_type=input("Enter type to park :").lower()
            vehicle_no=input("Enter vehicle_no : ")
            permit=False
            if vehicle_type=='accessible':
                ans=input("permit available(yes/no) : ").lower()
                permit=(ans=='yes')
            
            allocate_slot(parking_lot,vehicle_type,vehicle_no,permit)

        elif ch==3:
            vehicle_no=input("Enter vehicle_number to release :")
            release_parking_slot(parking_lot,vehicle_no)
   
        elif ch==4:
            display_status(parking_lot)
            
        elif ch==5:
            print("thanku for using this system")
            break
           
        else:
            print("Invalid choice please try again!!!")

        
        

if __name__=="__main__":
    main()