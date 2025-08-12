states_of_india=["Maharashtra","Karnataka","Goa","Tamilnadu","Kerala","Delhi","Rajasthan","Uttar Pradesh","Jharkhand","Assam","Himachal Pradesh","Chhattisgarh","Punjab","Haryana","Uttarakhand","Jammu and Kashmir","Andhra Pradesh","Nagaland","Manipur","Arunachal Pradesh","Mizoram","Sikkim","Meghalaya",]

print(states_of_india[0])   #first position is 0 on the state Maharashtra.....*/
print(states_of_india[-1])#print the position last state is present in code list 
states_of_india[3]="Bihar"#change the state of Tamilnadu to Bihar

states_of_india.append("Madhya Pradesh")#add Madhya Pradesh in the list in the last
states_of_india.extend(["Himachal Pradesh","Chhattisgarh","Punjab","Haryana","Uttarakhand","Jammu and Kashmir","Andhra Pradesh","Nagaland","Manipur","Arunachal Pradesh","Mizoram","Sikkim","Meghalaya"])#add all the states in the list

print(states_of_india)