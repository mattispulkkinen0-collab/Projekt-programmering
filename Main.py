#creates a list of very many timeslots due to stockings in the track and only one track allowed
time_slots = []

for hour in range (2,19):
    for minute in range(0,60):
        time_slots.append(f"{hour:02d}:{minute:02d}")

def dis_sta(dicipline): #this function assigns a station for each dicipline
    if dicipline in ["100m","200m","400m","800m","1600m"]:
        station = "track"
    elif dicipline in ["TJ"]:
        station = "LJpit 1"
    elif dicipline in ["LJ"]:
        station = "LJpit 2"
    elif dicipline in ["PV"]:
        station = "PV1"
    elif dicipline in ["HJ"]:
        station = "HJ1" or "HJ2"
    return station #return for draw_schddule
    


def namn_gren(filename):  #reads all the names and which diciplines they are in 
    
    result=[] #creates empty list
    infile = open(filename,"r") 
    lines = infile.readlines()
    total_antal = 0 #starts count at 0
 

    grenar = lines[0].strip().split(",") #decides the order of each dicipline. ex grenar = lines[0] gives the first dicipline


    for line in lines[1:]:  # reads all objects. 
        data=line.strip().split(",")
        rad = [data[0]] #rad = fisrt list
        

        

        for i in range(4,13): #reads all items of the list
            if data[i] !="": #if the item is empty ignore
                PR = float(data[i]) #creates a float of the item
                entered_dicipline=grenar[i]  #for example entered_dicipline=grenar[4]="100m"
                rad.append(entered_dicipline)#appends each items
                rad.append(PR)
                
      
        result.append(rad)
        
        antal = len(rad)-1#starts the counter for the helper function
        total_antal = total_antal+antal#return value
    return result, total_antal #returns for the checker and draw schedule
    




def draw_schedule(read_input):

    booked= ""#starts string for the timeslot checker
    antal_rader=0
    output_text = ""
    
    for athlete in read_input:
        name = athlete[0] #names the first item in list as name

        # to set the PR value right next to the dicipline value in the list zips them next to eachother
        for dicipline,PR in zip(athlete[1::2], athlete[2::2]):
            
            station = dis_sta(dicipline) #picks a station with the function dis_sta
            
            #for each timeslot in list
            for timeslot in time_slots:
                station_list=timeslot+ "-" + station #assings a station to a time slot
                athlete_list=timeslot+ "-" + name #assigns a name to a time slot

                
                #checks for empty slots and athlete not already in booked
                if station_list not in booked and athlete_list not in booked:#if the timeslot and name is empty continue
                    rad = f"{name} | Station: {station} | Dicipline: {dicipline} | PR: {PR} | Timeslot: {timeslot}"#creates the output format
                    print(rad)#just for viewing
                    output_text = output_text + rad + "\n" #creates variable for outfile
                    booked = booked+station_list+athlete_list #adds the name and athlets to the str booked for timeslots in the previos loop
                    antal_rader=antal_rader+1 #counter for helper
                    
                    break
    return antal_rader,output_text #return for the checker and print_to

def checker_antal(total_antal,antal_rader):
    #checks so that the number of rows in the schedule is the name as number of entries
    total_antal=int(total_antal/2) #since there are both PR and dicipline
    if total_antal!=int(antal_rader):
        print("OBS","entries:",total_antal,"rader:",antal_rader) #if not same
    else:
        print("Checker ok. Alla entries är bokade") #if same

def print_to(outfile, output_text):

    f = open(outfile, "w")
    print(output_text,file=f)
    f.close()

def main():

    filename = "athletes.csv" #vad heter filen

    outfile = "outfile.csv"

    read_input, total_antal = namn_gren(filename) #assigns read_input to draw_schduel
    
    antal_rader, output_text = draw_schedule(read_input)#creates variables for print_to and checker_antal

    checker_antal(total_antal,antal_rader)#run checker

    print_to(outfile, output_text)

    
    
main()


    

                
                
        

