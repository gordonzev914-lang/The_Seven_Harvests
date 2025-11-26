from fastapi import FastAPI
import uvicorn
import csv
from datetime import datetime
import csv
from sqliteConnector import sqlite_connector
from experiments import Soldier
from experiments import csv_to_pydict
from experiments import organize_by_distance
from experiments import Room
from experiments import House
app = FastAPI()




def action():
    dorm_a=House([])
    dorm_a.rooms_into_house(10)
    counter=0                
    tmp_list=[]
    tmp_list=(csv_to_pydict('data.csv'))#בבקשה הכנס לתוך פונקציה זו את הקובץ שלך
    for sol in tmp_list:
        if sol['in_room']==False:
            try_house=dorm_a.vacant_room(sol)
            if try_house==True:
                sol['in_room']=True
                counter+=1
                print(sol)
                print(counter)










if __name__=="__main__":
    uvicorn.run (app,host="localhost",port=8000)