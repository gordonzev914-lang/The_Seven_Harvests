
import csv

class Soldier:
    def __init__(self,soder_number,first_name:str,last_name:str,gender:str,city:str,distance:int,in_room:bool,room_number:int):
        self.soder_number=soder_number
        self.first_name=first_name
        self.list_name=last_name
        self.gender=gender
        self.city=city
        self.distance=distance
        self.in_room=in_room
        self.room_number=room_number
    def __str__(self):
        return f"soder_number {self.soder_number}, first_name {self.first_name}, list_name {self.list_name}, gender {self.gender}, city {self.city}, distance {self.distance}, in_room {self.in_room}, roo_number {self.room_number}"    
    




def csv_to_pydict(currint_file):
    with open(currint_file, mode='r') as file:
        csv_reader = csv.DictReader(file)  
        soldier_list = []  
        for row in csv_reader:
            row=Soldier(row['soder_nomber'],row['first_name'],row['last_name'],row['gender'], row['city'], row['distance'], False, None)
            soldier_list.append(row)
    # for soldier in soldier_list:
        # print(soldier)
    return [row.__dict__ for row in soldier_list]#אני המרתי כאן מרשימה של אובייקטים בחזרה לרשימה של מילונים בשביל שאוכל לעבוד איתם אתה יכול לראות אותם בתור אובייקטים אם רק תקפיא את ההחזרה ותפעיל את הלולאה וההדפסה הקפואים
    
# def organize_by_distance():
#     organizd_list=[]
#     first_list=csv_to_pydict('data.csv')
#     for soldier in first_list:
#         if soldier['distance']
#הפונקציה הזאת לא גמורה אני חשבתי שאוכל להשלים אותה אבל אם קיבלת את זה זה אומר שלא הספקתי מצטער    






class Room:
    def __init__(self,room_number,list_of_soldiers:list,full_room:bool=False):
        self.room_number=room_number
        self.list_of_soldiers=list_of_soldiers
        self.full_room=full_room

    def free_space(self):
        if len(self.list_of_soldiers)>=8:
            self.full_room=True
        return self.full_room    
            

class House:
    def __init__(self,list_of_rooms:list,full_house:bool=False,room_count=0):
        self.list_of_rooms=list_of_rooms
        self.full_house=full_house
        self.room_count=room_count
    def rooms_into_house(self,number_of_rooms=10):
            while self.room_count<number_of_rooms:
                room=Room(len(self.list_of_rooms)+1,[])
                self.list_of_rooms.append(room)
                self.room_count+=1
            return self.room_count
    def vacant_room(self,soldier:Soldier,counter=0):
        if self.room_count>counter:
            for room in self.list_of_rooms:
                room.free_space()
                if room.full_room==True:
                    counter+=1
                else:
                    room.list_of_soldiers.append(soldier)
                    soldier['room_number']=room.room_number
                    return True
                        
        else:
            self.full_house==True
            return False
        
        

dorm_a=House([])
dorm_a.rooms_into_house()
counter=0                
tmp_list=[]        

tmp_list=(csv_to_pydict('data.csv'))
for sol in tmp_list:
    if sol['in_room']==False:
        try_house=dorm_a.vacant_room(sol)
        if try_house==True:
            sol['in_room']=True
            counter+=1
            print(sol)
            print(counter)
            
            


    
   


    




