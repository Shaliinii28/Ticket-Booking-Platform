from flask import request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy import text
from sqlalchemy.orm import declarative_base
from flask_restful import Resource
from package import api
import yaml
import os
import json,requests
from flask_restx import Swagger

engine = create_engine('sqlite:///database.sqlite3')

class user(Resource):

    def get(self,user_id):
        try:
            with Session(engine) as session:
                #executing querry to find user details
                user_querry = text('select * from user where user_id=:user_id')
                user_querry_output = session.execute(user_querry,{'user_id':user_id})
                user_dict = user_querry_output.mappings().first()

                user_name = user_dict['name']
                gender = user_dict['gender']
                age = user_dict['age']
                email = user_dict['email']
                profile_photo = user_dict['profile_photo']

                return {'user_name':user_name,'gender':gender,'age':age,'email':email,'profile_photo':profile_photo,'user_id':user_id},200
        except:
            return '',400
    
    def put(self,user_id):
        try:
            with Session(engine) as session:
                user_dict= request.get_json()
                user_name = user_dict['name']
                gender = user_dict['gender']
                age = user_dict['age']
                email = user_dict['email']
                profile_photo = user_dict['profile_photo']
                print(user_dict)
                #Note that it is assumed that profile photo is saved at the user's end

                #executing querry to find user details
                user_querry = text('update user set name=:user_name,email=:email,gender=:gender,age=:age,profile_photo=:profile_photo where user_id=:user_id')
                session.execute(user_querry,{'user_id':user_id,'user_name':user_name,'email':email,'gender':gender,'age':int(age),'profile_photo':profile_photo})
                session.commit()
                print('yes')
                return '',200
        except:
            return '',400
        
    def delete(self,user_id):
        try:
            with Session(engine) as session:
                delete_querry = text('delete from user where user_id=:user_id')
                session.execute(delete_querry,{'user_id':user_id})
                session.commit()

                return '',200
        except:
            return '',400
    
class venue(Resource):
    def get(self,venue_id):
        venue_querry = text('select * from venue where venue_id=:venue_id')
        try:
            with Session(engine) as session:
                venue_querry_output = session.execute(venue_querry,{'venue_id':venue_id})
                venue_dict = venue_querry_output.mappings().first()
               
                if len(venue_dict) == 0:
                    return '',404
                else:
                    venue_address = venue_dict['venue_address']
                    venue_area = venue_dict['area']
                    venue_name = venue_dict['venue_name']
                    venue_city = venue_dict['city']
                    venue_capacity = venue_dict['capacity']
                    
                    return {'venue_address':venue_address,'venue_area':venue_area,'venue_name':venue_name,'venue_city':venue_city,'venue_capacity':venue_capacity,'venue_id':venue_id},200
        except:
            return '',400
    
    def put(self,venue_id):
        venue_dict = request.get_json()
        print(venue_dict)
        venue_address = venue_dict['venue_address']
        venue_area = venue_dict['area']
        venue_name = venue_dict['venue_name']
        venue_city = venue_dict['city']
        venue_capacity = venue_dict['capacity']

        try:
            with Session(engine) as session:
                update_querry = text('update venue set venue_address=:venue_address,venue_name=:venue_name,area=:venue_area,city=:venue_city,capacity=:venue_capacity where venue_id=:venue_id')
                session.execute(update_querry,{'venue_address':venue_address,'venue_area':venue_area,'venue_name':venue_name,'venue_city':venue_city,'venue_capacity':venue_capacity,'venue_id':venue_id})
                session.commit()

                return '',200
        
        except:
            return '',400
    
    def post(self):
        venue_dict = request.get_json()
        print(venue_dict)
        venue_address = venue_dict['venue_address']
        venue_area = venue_dict['area']
        venue_name = venue_dict['venue_name']
        venue_city = venue_dict['city']
        venue_capacity = venue_dict['capacity']
       

        try:
            with Session(engine) as session:
                update_querry = text('insert into venue(venue_address,venue_name,area,city,capacity) values(:venue_address,:venue_name,:venue_area,:venue_city,:venue_capacity)')
                session.execute(update_querry,{'venue_address':venue_address,'venue_area':venue_area,'venue_name':venue_name,'venue_city':venue_city,'venue_capacity':venue_capacity})
                session.commit()

                return '',200
        
        except:
            return '',400

    def delete(self,venue_id):
        try:
            with Session(engine) as session:
                delete_querry = text('delete from venue where venue_id=:venue_id')
                session.execute(delete_querry,{'venue_id':venue_id})
                session.commit()

                return '',200
        
        except:
            return '',400
        
class movie(Resource):
    def get(self,movie_id):
        movie_querry = text('select * from movie where movie_id=:movie_id')
        try:
            with Session(engine) as session:
                movie_querry_output = session.execute(movie_querry,{'movie_id':movie_id})
                movie_dict = movie_querry_output.mappings().first()

                movie_name = movie_dict['name']
                movie_description = movie_dict['description']
                movie_rating = movie_dict['rating']
                language = movie_dict['language']
                duration = movie_dict['duration']
                movie_poster = movie_dict['movie_poster']

                return {'duration':duration,'movie_name':movie_name,'movie_description':movie_description,'movie_rating':movie_rating,'language':language,'movie_poster':movie_poster,'movie_id':movie_id},200
        
        except:
            return '',400
    
    def put(self,movie_id):
        movie_dict = request.get_json()
        movie_name = movie_dict['name']
        movie_description = movie_dict['description']
        movie_rating = movie_dict['rating']
        language = movie_dict['language']
        duration = movie_dict['duration']
        movie_poster = movie_dict['movie_poster']

        try:
            with Session(engine) as session:
                movie_querry = text('update movie set name=:movie_name,rating=:movie_rating,language=:language,duration=:duration,description=:movie_description,movie_poster=:movie_poster where movie_id=:movie_id')
                session.execute(movie_querry,{'movie_id':movie_id,'movie_name':movie_name,'movie_rating':movie_rating,'language':language,'duration':duration,'movie_description':movie_description,'movie_poster':movie_poster})
                session.commit()

                return '',200
                
        except:
            return '',400
    
    def post(self):
        movie_dict = request.get_json()
        print(movie_dict)
        movie_name = movie_dict['name']
        movie_description = movie_dict['description']
        movie_rating = movie_dict['rating']
        language = movie_dict['language']
        duration = movie_dict['duration']
        movie_poster = movie_dict['movie_poster']

        try:
            with Session(engine) as session:
                movie_querry = text('insert into movie(name,rating,language,duration,description,movie_poster) values(:movie_name,:movie_rating,:language,:duration,:movie_description,:movie_poster)')
                session.execute(movie_querry,{'movie_name':movie_name,'movie_rating':movie_rating,'language':language,'duration':duration,'movie_description':movie_description,'movie_poster':movie_poster})
                session.commit()

                return '',200
                
        except:
            return '',400

    def delete(self,movie_id):
        try:
            with Session(engine) as session:
                delete_querry = text('delete from movie where movie_id=:movie_id')
                session.execute(delete_querry,{'movie_id':movie_id})
                session.commit()

                return '',200
        
        except:
            return '',400

class show(Resource):

    def get(self,show_id):
        show_querry = text('select * from show where show_id=:show_id')
        try:
            with Session(engine) as session:
                show_querry_output = session.execute(show_querry,{'show_id':show_id})
                show_movie_dict = show_querry_output.mappings().first()

                movie_id = show_movie_dict['movie_id']
                price = show_movie_dict['price']
                venue_id = show_movie_dict['venue_id']
                start_time = show_movie_dict['start_time']
                end_time = show_movie_dict['end_time']
                date = show_movie_dict['date']

                movie_querry = text('select * from movie where movie_id=:movie_id')
                venue_querry = text('select * from venue where venue_id=:venue_id')

                movie_querry_output = session.execute(movie_querry,{'movie_id':movie_id})
                movie_dict = movie_querry_output.mappings().first()

                venue_querry_output = session.execute(venue_querry,{'venue_id':venue_id})
                venue_dict = venue_querry_output.mappings().first()

                movie_name = movie_dict['name']
                venue_name = venue_dict['venue_name']


                booked_seats_query = text('select sum(ticket_qty) from booking where show_id=:show_id')
                booked_seats_output = session.execute(booked_seats_query,{'show_id':show_id})
                booked_seats_array = booked_seats_output.mappings().first()


                if booked_seats_array['sum(ticket_qty)'] == None:
                    booked_tickets = 0
                else:
                    booked_tickets = booked_seats_array['sum(ticket_qty)']

                total_tickets = venue_dict['capacity']
                available_tickets = int(total_tickets)-int(booked_tickets)

                return {'movie_name':movie_name,'venue_name':venue_name,'start_time':start_time,'end_time':end_time,'date':date,'price':price,'show_id':show_id,'available_tickets':available_tickets,'total_tickets':total_tickets},200
            

        except:
            return '',400
    
    def put(self,show_id):
        try:
            with Session(engine) as session:
                show_movie_dict = request.get_json()
                movie_name = show_movie_dict['movie_name']
                price = show_movie_dict['price']
                venue_name = show_movie_dict['venue_name']
                start_time = show_movie_dict['start_time']
                end_time = show_movie_dict['end_time']
                date = show_movie_dict['date']

                movie_querry = text('select * from movie where name=:movie_name')
                venue_querry = text('select * from venue where venue_name=:venue_name')

                movie_querry_output = session.execute(movie_querry,{'movie_name':movie_name})
                movie_dict = movie_querry_output.mappings().first()

                venue_querry_output = session.execute(venue_querry,{'venue_name':venue_name})
                venue_dict = venue_querry_output.mappings().first()

                movie_id = movie_dict['movie_id']
                venue_id= venue_dict['venue_id']

                update_querry = text('update show set movie_id=:movie_id,venue_id=:venue_id,start_time=:start_time,end_time=:end_time,date=:date,price=:price where show_id=:show_id')
                session.execute(update_querry,{'show_id':show_id,'movie_id':movie_id,'venue_id':venue_id,'start_time':start_time,'end_time':end_time,'date':date,'price':price})
                session.commit()

                return '',200
        except:
            return '',400
    
    def delete(self,show_id):
        try:
            with Session(engine) as session:
                delete_querry = text('delete from show where show_id=:show_id')
                session.execute(delete_querry,{'show_id':show_id})
                session.commit()

                return '',200
        
        except:
            return '',400
    
    def post(self):
        try:
            with Session(engine) as session:
                show_movie_dict = request.get_json()
                print(show_movie_dict)
                movie_name = show_movie_dict['movie_name']
                price = show_movie_dict['price']
                venue_name = show_movie_dict['venue_name']
                start_time = show_movie_dict['start_time']
                end_time = show_movie_dict['end_time']
                date = show_movie_dict['date']
                

                movie_querry = text('select * from movie where name=:movie_name')
                venue_querry = text('select * from venue where venue_name=:venue_name')

                movie_querry_output = session.execute(movie_querry,{'movie_name':movie_name})
                movie_dict = movie_querry_output.mappings().first()

                venue_querry_output = session.execute(venue_querry,{'venue_name':venue_name})
                venue_dict = venue_querry_output.mappings().first()

                movie_id = movie_dict['movie_id']
                venue_id= venue_dict['venue_id']

                insert_querry = text('insert into show(movie_id,venue_id,start_time,end_time,date,price) values(:movie_id,:venue_id,:start_time,:end_time,:date,:price)')
                session.execute(insert_querry,{'movie_id':movie_id,'venue_id':venue_id,'start_time':start_time,'end_time':end_time,'date':date,'price':price})
                session.commit()

                return '',200
        except:
            return '',400



class HelloWorld(Resource):    
    def get(self):
       print(json.dumps(api.__schema__))

api.add_resource(user,'/api/user_info/<int:user_id>','/api/user_info')
api.add_resource(venue,'/api/venue_info/<int:venue_id>','/api/venue_info')
api.add_resource(movie,'/api/movie_info/<int:movie_id>','/api/movie_info')
api.add_resource(show,'/api/show_info/<int:show_id>','/api/show_info')
api.add_resource(HelloWorld,'/documentation')
