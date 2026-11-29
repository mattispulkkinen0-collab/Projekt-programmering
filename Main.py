time_slots = ["09:00", "09:30", "10:00","10:30","11:00","11:30","12:00","12:30","13:00","13:30","14:00","14:30","15:00","15:30","16:00","16:30","17:00","17:30","18:00"]

def dis_sta(dicipline):
    if dicipline in ["400m", "200m", "100m"]:
        station = "track 1"
    elif dicipline in ["800m", "1600m"]:
        station = "track 2"
    elif dicipline in ["LJ", "TJ"]:
        station = "pit 1"
    elif dicipline == "PV":
        station = "polebar"
    elif dicipline == "HJ":
        station = "Highjumpstop"
    return station
    


def namn_gren():  #läser in alla namn och vilka grenar de deltar i
    
    result=[] #skapar lista med alla namn
    infile = open("athletes.csv","r")
    lines = infile.readlines()
 

    grenar = lines[0].strip().split(",") #fastställer ordningen på grenarna


    for line in lines[1:]:  # läser in alla obejkt på varje line. 
        data=line.strip().split(",")
        rad = [data[0]]
        

        
        for i in range(4,13):
            if data[i] !="": #om raden är tom skippa
                entered_dicipline=grenar[i] 
                rad.append(entered_dicipline)
      
        result.append(rad)
    return result
    




def draw_schedule(read_input):

    booked= ""
    
    for athlete in read_input:
        name = athlete[0]

        
        for dicipline in athlete[1:]:

            
            station = dis_sta(dicipline)

            for timeslot in time_slots:
                station_list=timeslot+ "-"+ station
                athlete_list=timeslot+"-"+ name

                
                if station_list not in booked and athlete_list not in booked:
                    print(name,station,timeslot)
                    booked = booked+station_list+athlete_list
                    
                    break

def main():

    read_input = namn_gren()
    
    draw_schedule(read_input)
    
main()


    

                
                
        

