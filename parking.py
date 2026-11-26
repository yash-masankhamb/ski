def create_parking_lot():
    p_l=[]
    st={
        'b':'bike',
        'c':'car',
        'e':'ev',
        'a':'accessible'
    }
    for pre,type in st.items():
        cnt=int(input(f"enter the number of {type} slots : "))
        for i in range(1,cnt+1):
            slot={
                'id':pre+str(i),
                'type':type,
                'occupied':False,
                'v_no':None
            }
            p_l.append(slot)
    return p_l

def d_a(p_l):
    flag=False
    for slot in p_l:
        if not slot['occupied']:
            print(slot['id'],"-",slot['type'])
            flag=True
        
    if not flag:
        print('no available slots!!!')
        
def suitable(v_t,p_l):
    for slot in p_l:
        if slot['type']==v_t and not slot['occupied']:
            return slot
    print('no slot found')

def allocate(v_t,v_no,permit,p_l):
    slot=suitable(v_t,p_l)
    if slot is None:
        print('slot not found')
    else:
        print(f"slot {slot['id']} allocated successfully to v_no :{v_no}")
        slot['occupied']=True
        slot['v_no']=v_no


def release(v_no,p_l):
    flag=False
    for slot in p_l:
        if slot['v_no']==v_no and slot['occupied']:
            flag=True
            slot['occupied']=False
            slot['v_no']=None
            print(f"{v_no} vehicle is released")
            return

    
    if not flag:
        print('vehicle was not parked ')

def status(p_l):

    for slot in p_l:
        if slot['occupied']:
            print(f"{slot['id']}-{slot['type']}-{slot['v_no']}-stautus : True")
    

def main():
    p_l=create_parking_lot()

    while True:
        print("-----Main Menu-------")
        print("1.To display available parking slots")
        print("2.To allocate parking slot")
        print("3.To release parking slot")
        print("4.To display parking status")
        print("5.To exit")
        ch=int(input("Enter ur choice 1/2/3/4/(5 to exit) : "))

        if ch==1:
            d_a(p_l)
        
        if ch==2:
            permit=False
            v_t=input("enter type :").lower()
            v_no=input("enter v_no : ").lower()
            if v_t=='accessible':
                ans=input("yes/no : ").lower()
                permit=(ans=='yes')
            allocate(v_t,v_no,permit,p_l)

        if ch==3:
            v_no=input("enter v_no to release : ").lower()
            release(v_no,p_l)

        if ch==4:
            status(p_l)
        
        elif ch==5:
            break

if __name__=='__main__':
    main()

