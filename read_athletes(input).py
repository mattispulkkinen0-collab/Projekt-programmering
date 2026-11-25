#skriver ut alla Namn i listan samt vilka grenar de deltar i

def namn_gren():

    infile = open("athletes.csv","r")
    lines = infile.readlines()

    grenar = lines[0].strip().split(",")


    for line in lines:
        data=line.strip().split(",")
        print(data[0])


        for i in range(4,13):
            if data[i] !="":
                print (grenar[i])


namn_gren()

    
