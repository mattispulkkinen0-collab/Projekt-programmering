time_slots = ["08:00","08:15","08:45","09:00","09:15", "09:30","09:45", "10:00","10:15","10:30","10:45","11:00","11:15","11:30","11:45","12:00","12:15","12:30",
              "12:45","13:00","13:15","13:30","13:45","14:00","14,15","14:30","14:45","15:00","15:15","15:30","15:45","16:00","16:15",
              "16:30","16:45","17:00","17:15","17:30","17:45","18:00"]

def dis_sta(dicipline):
    if dicipline in ["100m"]:
        station = "track 1"
    elif dicipline in ["200m"]:
        station = "track 2"
    elif dicipline in ["400m"]:
        station = "track 3"
    elif dicipline in ["800m"]:
        station = "track 4"
    elif dicipline in ["1600m"]:
        station = "track 5"
    elif dicipline in ["TJ"]:
        station = "pit 1"
    elif dicipline in ["LJ"]:
        station = "pit 2"
    elif dicipline == "PV":
        station = "polebar"
    elif dicipline == "HJ":
        station = "Highjumpstop"
    return station
    


def namn_gren(filename):  #läser in alla namn och vilka grenar de deltar i
    
    result=[] #skapar lista med alla namn
    infile = open(filename,"r")
    lines = infile.readlines()
    total_antal = 0
 

    grenar = lines[0].strip().split(",") #fastställer ordningen på grenarna


    for line in lines[1:]:  # läser in alla obejkt på varje line. 
        data=line.strip().split(",")
        rad = [data[0]]
        

        
        for i in range(4,13):
            if data[i] !="": #om raden är tom skippa
                entered_dicipline=grenar[i] 
                rad.append(entered_dicipline)
      
        result.append(rad)
        
        antal = len(rad)-1#räknar antalet entries
        total_antal = total_antal+antal
    return result, total_antal
    




def draw_schedule(read_input):

    booked= ""
    antal_rader=0
    
    for athlete in read_input:
        name = athlete[0]

        
        for dicipline in athlete[1:]:

            
            station = dis_sta(dicipline)

            for timeslot in time_slots:
                station_list=timeslot+ "-"+ station
                athlete_list=timeslot+"-"+ name

                
                if station_list not in booked and athlete_list not in booked:
                    print(name,"plats:",station,"gren:",dicipline,"tid:",timeslot)
                    booked = booked+station_list+athlete_list

                    antal_rader=antal_rader+1
                    
                    break
    return antal_rader

def checker_antal(total_antal,antal_rader):
    #kollar så att antalet rader i scheduce är samma som antal entries
    if total_antal!=antal_rader:
        print("OBS antal entries och listans längd stämmer inte, någon entry finns inte med","entries:",total_antal,"rader i listan:",antal_rader)
    else:
        print("alla entries är bokade")


def main():

    filename = "athletes.csv" #vad heter filen

    read_input, total_antal = namn_gren(filename) #assignar read_input till draw_schduel
    
    antal_rader = draw_schedule(read_input)

    checker_antal(total_antal,antal_rader)
    
main()


    

                
                
        

