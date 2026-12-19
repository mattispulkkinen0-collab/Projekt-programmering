# Projekt-programmering

Input format: 

Name,Sex,Age,Country,LJ,TJ,HJ,PV,100m,200m,400m,800m,1600m
Elijah Smith,M,35,Spain,,,1.49,2.02,10.9,,58.0,,
Maria Karlsson,F,18,UK,5.9,14.28,1.26,,11.77,,52.35,,
Amelia Brown,F,35,Germany,,15.74,,,,,,131.95,



Output format:

Elijah Smith | Station: HJ1 | Dicipline: HJ | PR: 1.49 | Timeslot: 02:00
Elijah Smith | Station: PV1 | Dicipline: PV | PR: 2.02 | Timeslot: 02:01
Elijah Smith | Station: track | Dicipline: 100m | PR: 10.9 | Timeslot: 02:02

Program structure:


def main():

    filename = "athletes.csv" #infile

    outfile = "outfile.csv" #outfile

    read_input, total_antal = namn_gren(filename) #assigns read_input to draw_schduel #parser
    
    antal_rader, output_text = draw_schedule(read_input)#creates variables for print_to and checker_antal #schedule drawer

    checker_antal(total_antal,antal_rader)#run checker #checker function checks so that number of rows is the same as the number of entries

    print_to(outfile, output_text) #function for output

    
    
main()
