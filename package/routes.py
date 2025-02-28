from package import app,bcrypt
from flask import render_template,redirect,request,flash,url_for
import os,requests
from PIL import Image
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy import select,text
import json
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

engine = create_engine('sqlite:///database.sqlite3')

@app.route('/',methods = ['GET','POST'])
def home():
    return render_template('home.html')

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method == 'POST':
        passsword = request.form['pwd']
        email = request.form['email']

        querry_string = text('select * from user where email =:x')
        with Session(engine) as session:
            querry_output = session.execute(querry_string,{'x':email})
            querry_array = querry_output.mappings().first()

            if querry_array == None:
                user_check = False
                user_password = 'nothingagasgasdgsatasgasgastsg'
                return render_template('login.html',error='Email Address not found. Please check')

            if len(querry_array)>0:
                user_check = True
                user_password = querry_array['password']
            
        
            if user_check and bcrypt.check_password_hash(user_password,passsword):
                return redirect(url_for('explore',user_id=querry_array['user_id']))
            else:
                flash('Invalid Login Credentials. Please check')
                return render_template('login.html',error='Invalid Login Credentials. Please check')

    else:
        return render_template('login.html',error=None)

def encryption(x):
    encrypted_password = bcrypt.generate_password_hash(x).decode('utf-8')
    return encrypted_password

def savepic(image,email):
    title,extension = os.path.splitext(image.filename)
    pic_name = str(email)+extension
    picture_path = os.path.join(app.root_path,'static/profile_pictures',pic_name)
    pic = Image.open(image)
    pic.save(picture_path)
    return pic_name

def save_movie_pic(image,email):
    title,extension = os.path.splitext(image.filename)
    pic_name = str(email)+extension
    picture_path = os.path.join(app.root_path,'static/movie_posters',pic_name)
    pic = Image.open(image)
    pic.save(picture_path)
    return pic_name
    
def save_logo(image,email):
    title,extension = os.path.splitext(image.filename)
    pic_name = str(email)+extension
    picture_path = os.path.join(app.root_path,'static/logo',pic_name)
    pic = Image.open(image)
    pic.save(picture_path)
    return pic_name


@app.route('/register',methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        passsword = request.form['pwd']
        email = request.form['email']
        gender = request.form['gender']
        pic = request.files['pic']
        picture_name = savepic(pic,email)
        encrypted_pwd = encryption(passsword)

        querry = text('select * from user where email = :x')

        with Session(engine) as session:
            users = session.execute(querry,{'x':email}).mappings().all()
            if len(users)>0:
                flash('This email is already in use. Please use another one')
                return redirect('/register')
            else:
                insert_querry = text('insert into user(name,gender,email,age,profile_photo,password)values(:name,:gender,:email,:age,:profile_photo,:password)')
                session.execute(insert_querry,{'name':name,'email':email,'gender':gender,'age':age,'password':encrypted_pwd,'profile_photo':picture_name})
                session.commit()
                flash('User Registration Successful','success')
                return redirect('/')
    else:
        return render_template('register.html')

def get_timing(start,end):
    if int(start)<10:
        start_string = '0'+str(start)
    else:
        start_string = str(start)
    
    if int(end)<10:
        end_string = '0'+str(end)
    else:
        end_string = str(end)
    
    timing_string = start_string+':00 to '+ end_string + ':00'

    return timing_string

@app.route('/<int:user_id>/explore',methods=['GET','POST'])
def explore(user_id):       
    querry_string = text('select * from user where user_id =:x')
    with Session(engine) as session:
        querry_output = session.execute(querry_string,{'x':user_id})
        querry_array = querry_output.mappings().first()

        #querrying about available movies
        movie_querry = text('select name from movie')
        movie_querry_output = session.execute(movie_querry)
        movie_array = movie_querry_output.mappings().all()
        movie_list = []
        for item in movie_array:
            movie_list.append(item['name'])
        
        #querrying about available cities
        city_querry = text('select distinct city from venue')
        city_querry_output = session.execute(city_querry)
        city_array = city_querry_output.mappings().all()
        city_list = []
        for item in city_array:
            city_list.append(item['city'])
        
        #querrying about available dates
        date_querry = text('select distinct date from show')
        date_querry_output = session.execute(date_querry)
        date_array = date_querry_output.mappings().all()
        date_list = []
        for item in date_array:
            date_list.append(item['date'])
        
        #fetching data from the form
        selected_movie = request.args.get('movie',None)
        selected_city = request.args.get('city',None)
        selected_date = request.args.get('date',None)
        show_information_array = []
        search_flag = False
        show_found_flag = False

        if selected_city!=None and selected_date!=None and selected_movie!=None:
            search_flag = True
            #writing a querry to fetch desirable shows
            if selected_movie!='All' and selected_date!='All' and selected_city!='All':
                desired_shows = text('select * from show where movie_id = (select movie_id from movie where name=:movie_name) and venue_id in (select venue_id from venue where city=:city_name) and date=:selected_date')
                desired_shows_output = session.execute(desired_shows,{'movie_name':selected_movie,'city_name':selected_city,'selected_date':selected_date})
            elif selected_movie == 'All' and selected_date!='All' and selected_city!='All':
                desired_shows = text('select * from show where venue_id in (select venue_id from venue where city=:city_name) and date=:selected_date')
                desired_shows_output = session.execute(desired_shows,{'city_name':selected_city,'selected_date':selected_date})
            elif selected_movie == 'All' and selected_date =='All' and selected_city!='All':
                desired_shows = text('select * from show where venue_id in (select venue_id from venue where city=:city_name)')
                desired_shows_output = session.execute(desired_shows,{'city_name':selected_city})
            elif selected_movie == 'All' and selected_date =='All' and selected_city =='All':
                desired_shows = text('select * from show')
                desired_shows_output = session.execute(desired_shows)
            elif selected_movie!='All' and selected_date =='All' and selected_city!='All':
                desired_shows = text('select * from show where movie_id = (select movie_id from movie where name=:movie_name) and venue_id in (select venue_id from venue where city=:city_name)')
                desired_shows_output = session.execute(desired_shows,{'movie_name':selected_movie,'city_name':selected_city})
            elif selected_movie!='All' and selected_date =='All' and selected_city =='All':
                desired_shows = text('select * from show where movie_id = (select movie_id from movie where name=:movie_name)')
                desired_shows_output = session.execute(desired_shows,{'movie_name':selected_movie})
            elif selected_movie =='All' and selected_date!='All' and selected_city =='All':
                desired_shows = text('select * from show where date=:selected_date')
                desired_shows_output = session.execute(desired_shows,{'selected_date':selected_date})
            elif selected_movie!='All' and selected_date!='All' and selected_city =='All':
                desired_shows = text('select * from show where movie_id = (select movie_id from movie where name=:movie_name) and date=:selected_date')
                desired_shows_output = session.execute(desired_shows,{'movie_name':selected_movie,'selected_date':selected_date})

            desired_shows_array = desired_shows_output.mappings().all()
            print(desired_shows_array)

            for item in desired_shows_array:
                show_info = {}
                price = item['price']
                start_time = item['start_time']
                end_time = item['end_time']
                date = item['date']
                movie_id = item['movie_id']
                venue_id = item['venue_id']
                show_id = item['show_id']
                timings = get_timing(start_time,end_time)

                this_movie_query = text('select * from movie where movie_id=:movie_id')
                this_venue_query = text('select * from venue where venue_id=:venue_id')

                this_movie_output = session.execute(this_movie_query,{'movie_id':movie_id})
                this_venue_output = session.execute(this_venue_query,{'venue_id':venue_id})

                this_movie_dict = this_movie_output.mappings().first()
                this_venue_dict = this_venue_output.mappings().first()

                movie_name = this_movie_dict['name']
                movie_description = this_movie_dict['description']
                movie_rating = this_movie_dict['rating']
                language = this_movie_dict['language']
                duration = this_movie_dict['duration']
                movie_poster = this_movie_dict['movie_poster']

                venue_address = this_venue_dict['venue_address']
                venue_area = this_venue_dict['area']
                venue_name = this_venue_dict['venue_name']

                total_seats = this_venue_dict['capacity']
                booked_seats_query = text('select sum(ticket_qty) from booking where show_id=:show_id')
                booked_seats_output = session.execute(booked_seats_query,{'show_id':show_id})
                booked_seats_array = booked_seats_output.mappings().first()
                booked_tickets = booked_seats_array['sum(ticket_qty)']

                if booked_tickets!=None:
                    available_tickets = total_seats-booked_tickets
                else:
                    available_tickets = total_seats
                
                if available_tickets == 0:
                    availability_flag = False
                else:
                    availability_flag = True
                
                show_info = {'movie_name':movie_name,'availability_flag':availability_flag,'movie_description':movie_description,'price':price,'venue_name':venue_name,'venue_address':venue_address,'date':date,'rating':movie_rating,'language':language,'available_tickets':available_tickets,'movie_poster':movie_poster,'venue_area':venue_area,'timings':timings,'duration':duration,'show_id':show_id}

                show_information_array.append(show_info)
            
            if len(show_information_array) == 0:
                show_found_flag = False
            else:
                show_found_flag = True


    return render_template('explore.html',user_name=querry_array['name'],user_id=user_id,movie_list=movie_list,city_list=city_list,date_list=date_list,search_flag=search_flag,show_information_array=show_information_array,show_found_flag=show_found_flag)


@app.route('/booking/<int:user_id>/<int:show_id>',methods=['GET','POST'])
def booking(show_id,user_id):
    if request.method == 'GET':
        with Session(engine) as session:
            show_querry = text('select * from show where show_id=:show_id')
            movie_querry = text('select * from movie where movie_id=:movie_id')
            venue_querry = text('select * from venue where venue_id=:venue_id')

            show_querry_output = session.execute(show_querry,{'show_id':show_id})
            show_movie_dict = show_querry_output.mappings().first()

            movie_id = show_movie_dict['movie_id']
            price = show_movie_dict['price']
            venue_id = show_movie_dict['venue_id']
            start_time = show_movie_dict['start_time']
            end_time = show_movie_dict['end_time']
            date = show_movie_dict['date']
            timings = get_timing(start_time,end_time)

            movie_querry_output = session.execute(movie_querry,{'movie_id':movie_id})
            movie_dict = movie_querry_output.mappings().first()

            venue_querry_output = session.execute(venue_querry,{'venue_id':venue_id})
            venue_dict = venue_querry_output.mappings().first()

            movie_name = movie_dict['name']
            movie_description = movie_dict['description']
            movie_rating = movie_dict['rating']
            language = movie_dict['language']
            duration = movie_dict['duration']
            movie_poster = movie_dict['movie_poster']

            venue_address = venue_dict['venue_address']
            venue_area = venue_dict['area']
            venue_name = venue_dict['venue_name']

            show_info = {'movie_name':movie_name,'movie_description':movie_description,'price':price,'venue_name':venue_name,'venue_address':venue_address,'date':date,'rating':movie_rating,'language':language,'movie_poster':movie_poster,'venue_area':venue_area,'timings':timings,'duration':duration,'show_id':show_id}

            return render_template('booking.html',show_info=show_info,user_id=user_id)

    if request.method == 'POST':
        ticket_qty = request.form['ticket_qty']

        with Session(engine) as session:
            insert_querry = text('insert into booking (user_id,show_id,ticket_qty) values(:user_id,:show_id,:ticket_qty)')
            session.execute(insert_querry,{'user_id':user_id,'show_id':show_id,'ticket_qty':int(ticket_qty)})
            session.commit()

            booking_querry = text('select booking_id from booking where show_id=:show_id and user_id=:user_id and ticket_qty=:ticket_qty')
            booking_output = session.execute(booking_querry,{'show_id':show_id,'user_id':user_id,'ticket_qty':ticket_qty})
            booking_array = booking_output.mappings().first()
            booking_id = booking_array['booking_id']

        return redirect(url_for('ticket_generation',booking_id=booking_id))

@app.route('/ticket_generation/<int:booking_id>')
def ticket_generation(booking_id):
    with Session(engine) as session:
        booking_querry = text('select * from booking where booking_id=:booking_id')
        booking_output = session.execute(booking_querry,{'booking_id':booking_id})
        booking_array = booking_output.mappings().first()

        show_id = booking_array['show_id']
        user_id = booking_array['user_id']
        ticket_qty = booking_array['ticket_qty']

        #executing querry to find show details
        show_querry = text('select * from show where show_id=:show_id')
        show_querry_output = session.execute(show_querry,{'show_id':show_id})
        show_movie_dict = show_querry_output.mappings().first()

        movie_id = show_movie_dict['movie_id']
        price = show_movie_dict['price']
        venue_id = show_movie_dict['venue_id']
        start_time = show_movie_dict['start_time']
        end_time = show_movie_dict['end_time']
        date = show_movie_dict['date']
        timings = get_timing(start_time,end_time)

        #executing querry to find movie and venue details
        movie_querry = text('select * from movie where movie_id=:movie_id')
        venue_querry = text('select * from venue where venue_id=:venue_id')
        movie_querry_output = session.execute(movie_querry,{'movie_id':movie_id})
        movie_dict = movie_querry_output.mappings().first()

        venue_querry_output = session.execute(venue_querry,{'venue_id':venue_id})
        venue_dict = venue_querry_output.mappings().first()

        movie_name = movie_dict['name']
        movie_description = movie_dict['description']
        movie_rating = movie_dict['rating']
        language = movie_dict['language']
        duration = movie_dict['duration']
        movie_poster = movie_dict['movie_poster']

        venue_address = venue_dict['venue_address']
        venue_area = venue_dict['area']
        venue_name = venue_dict['venue_name']

        #calculating total amount
        total_amount = int(ticket_qty) * int(price)

        #executing querry to find user details
        user_querry = text('select * from user where user_id=:user_id')
        user_querry_output = session.execute(user_querry,{'user_id':user_id})
        user_dict = user_querry_output.mappings().first()
        user_name = user_dict['name']
        gender = user_dict['gender']
        if gender == 'Male':
            salutation = 'Mr.'
        else:
            salutation = 'Mrs'

        ticket_details = {'salutation':salutation,'movie_name':movie_name,'date':date,'venue_name':venue_name,'venue_address':venue_address,'total_amount':total_amount,'timings':timings,'user_name':user_name}

        return render_template('ticket_generation.html',ticket_details=ticket_details,user_id=user_id)

@app.route('/user_details/<int:user_id>')
def user_details(user_id):
    my_url = 'http://127.0.0.1:5000/api/user_info/' + str(user_id)
    user_info = requests.get(my_url)
    user_data = user_info.json()
    return render_template('user_details.html',user_data=user_data)

@app.route('/update_user_details/<int:user_id>',methods=['GET','POST'])
def update_user_details(user_id):
    if request.method == 'POST':
        my_url = 'http://127.0.0.1:5000/api/user_info/' + str(user_id)
        user_email = request.form['email']
        user_name = request.form['user_name']
        user_age = request.form['age']
        user_gender = request.form['gender']
        user_picture = request.files['profile_photo']
        
        if user_picture.filename is None:
            new_picture_name = 'default.jpg'
            print('yes')
        else:
            new_picture_name = savepic(user_picture,user_email)
        
        request_result = requests.put(my_url,json={'email':user_email,'gender':user_gender,'age':user_age,'name':user_name,'profile_photo':new_picture_name})
        print(request_result.status_code)
        if request_result.status_code == 200:
            print('details updated successfully')
            return redirect(url_for('explore',user_id=user_id))
        else:
            print('there was some error')
    else:
        my_url = 'http://127.0.0.1:5000/api/user_info/' + str(user_id)
        user_info = requests.get(my_url)
        user_data = user_info.json()
        return render_template('user_update.html',user_data=user_data,user_id=user_id)
        


@app.route('/delete_user_account/<int:user_id>')
def delete_user_account(user_id):
    my_url = 'http://127.0.0.1:5000/api/user_info/' + str(user_id)
    request_result = requests.delete(my_url)
    print(request_result.status_code)
    if request_result.status_code == 200:
        print('details deleted successfully')
        return redirect('/')
    else:
        print('there was some error')

@app.route('/transaction_history/<int:user_id>')
def transaction_history(user_id):
    with Session(engine) as session:
        show_querry = text('select * from booking where user_id=:user_id')
        querry_ouput = session.execute(show_querry,{'user_id':user_id})
        querry_array = querry_ouput.mappings().all()

        transaction_array = []
        count = 1

        for item in querry_array:
            show_id = item['show_id']
            ticket_qty = item['ticket_qty']
            my_url = 'http://127.0.0.1:5000/api/show_info/' + str(show_id)

            request_output = requests.get(my_url)
            show_details = request_output.json()

            movie_name = show_details['movie_name']
            venue_name = show_details['venue_name']
            start_time = show_details['start_time']
            end_time = show_details['end_time']
            date = show_details['date']
            price = show_details['price']
            amount_paid = int(ticket_qty) * int(price)
            timings = get_timing(start_time,end_time)

            transaction_info = {'movie_name':movie_name,'venue_name':venue_name,'date':date,'amount_paid':amount_paid,'timings':timings,'count':count,'ticket_qty':ticket_qty}
            transaction_array.append(transaction_info)
            count = count+1
        
        if len(transaction_array)>0:
            return render_template('transaction.html',record_found=True,transaction_array=transaction_array)
        else:
            return render_template('transaction.html',record_found=False)
            

@app.route('/show_management')
def show_management():
    running_shows = []
    with Session(engine) as session:
        show_querry = text('select show_id from show')
        show_querry_output = session.execute(show_querry)
        show_array = show_querry_output.mappings().all()
        for item in show_array:
            this_show_id = item['show_id']
            my_url = 'http://127.0.0.1:5000/api/show_info/' + str(this_show_id)
            this_show_request = requests.get(my_url)
            this_show_info = this_show_request.json()
            running_shows.append(this_show_info)
        
        if len(running_shows) == 0:
            show_found_flag = False
        else:
            show_found_flag = True
        
        return render_template('show_management.html',show_found_flag=show_found_flag,running_shows=running_shows)
        

@app.route('/venue_management')
def venue_management():
    present_venues = []
    with Session(engine) as session:
        venue_querry = text('select venue_id from venue')
        venue_querry_output = session.execute(venue_querry)
        venue_array = venue_querry_output.mappings().all()
        for item in venue_array:
            this_venue_id = item['venue_id']
            my_url = 'http://127.0.0.1:5000/api/venue_info/' + str(this_venue_id)
            this_venue_request = requests.get(my_url)
            this_venue_info = this_venue_request.json()
            present_venues.append(this_venue_info)
        
        if len(present_venues) == 0:
            venue_found_flag = False
        else:
            venue_found_flag = True
        
        return render_template('venue_management.html',venue_found_flag=venue_found_flag,present_venues=present_venues)

@app.route('/movie_management')
def movie_management():
    present_movie = []
    with Session(engine) as session:
        movie_querry = text('select movie_id from movie')
        movie_querry_output = session.execute(movie_querry)
        movie_array = movie_querry_output.mappings().all()
        for item in movie_array:
            this_movie_id = item['movie_id']
            my_url = 'http://127.0.0.1:5000/api/movie_info/' + str(this_movie_id)
            this_movie_request = requests.get(my_url)
            this_movie_info = this_movie_request.json()
            present_movie.append(this_movie_info)
        
        if len(present_movie) == 0:
            movie_found_flag = False
        else:
            movie_found_flag = True
        
        return render_template('movie_management.html',movie_found_flag=movie_found_flag,present_movie=present_movie)

def analytics_figure(x,y,xlabel,ylabel,title,name):
    plt.bar(x,y,align='center')
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    picture_path = os.path.join(app.root_path,'static/analytics',name)
    plt.savefig(picture_path)
    plt.close()

@app.route('/analytics')
def analytics():
    all_querry = text('select * from movie inner join show on movie.movie_id=show.movie_id inner join booking on booking.show_id=show.show_id')
    with Session(engine) as session:
        querry_sql = session.execute(all_querry)
        querry_result = querry_sql.mappings().all()
        df = pd.DataFrame(querry_result)
        df['revenue'] = df['price']*df['ticket_qty']

        movie_wise_revenue = df.groupby(by='name')['revenue'].sum()
        #generating plot for movie wise revenue
        
        movies = pd.Series(movie_wise_revenue.index)
        revenue = movie_wise_revenue
        movie_figure_name = 'movie_wise.png'
        analytics_figure(movies,revenue,'Movies','Revenue','Movie Wise Revenue Collection',movie_figure_name)
        

        movie_language_wise_revenue = df.groupby(by='language')['revenue'].sum()
        #generating plot for language wise revenue
        language = pd.Series(movie_language_wise_revenue.index)
        l_revenue = movie_language_wise_revenue
        language_figure_name = 'language_wise.png'
        analytics_figure(language,l_revenue,'Movie Language','Revenue','Movie Language wise Revenue Collection',language_figure_name)
        
        city_revenue_querry = text('select * from venue inner join show on venue.venue_id=show.venue_id inner join booking on booking.show_id=show.show_id')
        city_revenue_query = session.execute(city_revenue_querry)
        city_revenue_query_result = city_revenue_query.mappings().all()
        city_revenue_df = pd.DataFrame(city_revenue_query_result)
        city_revenue_df['revenue'] = city_revenue_df['price']*city_revenue_df['ticket_qty']

        city_wise_revenue = city_revenue_df.groupby(by='city')['revenue'].sum()
        #generating plot for city wise revenue
        city = pd.Series(city_wise_revenue.index)
        c_revenue = city_wise_revenue
        city_figure_name = 'city_wise.png'
        analytics_figure(city,c_revenue,'Cities','Revenue','City wise Revenue Collection',city_figure_name)

        venue_wise_revenue = city_revenue_df.groupby(by='venue_name')['revenue'].sum()

        #generating plot for venue wise revenue
        venue = pd.Series(venue_wise_revenue.index)
        v_revenue = venue_wise_revenue
        venue_figure_name = 'venue_wise.png'
        analytics_figure(venue,v_revenue,'Venue Name','Revenue','Venue wise revenue collection',venue_figure_name)

        return render_template('analytics.html')

@app.route('/update_venue/<int:venue_id>',methods=['GET','POST'])
def update_venue(venue_id):
    if request.method == 'GET':
        my_url = 'http://127.0.0.1:5000/api/venue_info/' + str(venue_id)
        venue_request = requests.get(my_url)

        venue_data = venue_request.json()
        return render_template('update_venue.html',venue_data=venue_data,venue_id=venue_id)
    
    if request.method == 'POST':
        my_url = 'http://127.0.0.1:5000/api/venue_info/' + str(venue_id)
        venue_name = request.form['venue_name']
        venue_area = request.form['area']
        venue_city = request.form['city']
        venue_address = request.form['venue_address']
        venue_capacity = request.form['capacity']

        update_request = requests.put(my_url,json={'venue_name':venue_name,'venue_address':venue_address,'area':venue_area,'city':venue_city,'capacity':venue_capacity,'venue_id':venue_id})

        if update_request.status_code == 200:
            print('The update was successful')
            flash('Venue was updated Successfully')
            return redirect(url_for('venue_management'))
        else:
            flash('Oops we encountered some error')
            print('Oops we encountered some error')
            return redirect(url_for('venue_management'))


@app.route('/delete_venue/<int:venue_id>',methods=['GET','POST'])
def delete_venue(venue_id):
    my_url = 'http://127.0.0.1:5000/api/venue_info/' + str(venue_id)

    delete_request = requests.delete(my_url)

    if delete_request.status_code == 200:
        print('The delete was successfull')
        flash('Venue was deleted Successfully')
        return redirect(url_for('venue_management'))
    else:
        flash('Oops we encountered some error')
        return redirect(url_for('venue_management'))
        
    
@app.route('/create_venue',methods=['GET','POST'])
def create_venue():
    if request.method == 'GET':
        return render_template('create_venue.html')
    
    if request.method == 'POST':
        my_url = 'http://127.0.0.1:5000/api/venue_info'
        venue_name = request.form['venue_name']
        venue_area = request.form['area']
        venue_city = request.form['city']
        venue_address = request.form['venue_address']
        venue_capacity = request.form['capacity']

        create_request = requests.post(my_url,json={'venue_name':venue_name,'venue_address':venue_address,'area':venue_area,'city':venue_city,'capacity':venue_capacity})

        if create_request.status_code == 200:
            print('The venue was created successfully')
            flash('The venue was created successfully')
            return redirect(url_for('venue_management'))
        else:
            print('Oops we encountered some error')
            flash('Oops we encountered some error')
            return redirect(url_for('venue_management'))


@app.route('/update_movie/<int:movie_id>',methods=['GET','POST'])
def update_movie(movie_id):
    if request.method == 'GET':
        my_url = 'http://127.0.0.1:5000/api/movie_info/' + str(movie_id)
        movie_request = requests.get(my_url)
        movie_data = movie_request.json()
        return render_template('update_movie.html',movie_data=movie_data,movie_id=movie_id)
    
    if request.method == 'POST':
        my_url = 'http://127.0.0.1:5000/api/movie_info/' + str(movie_id)
        name = request.form['name']
        rating = request.form['rating']
        language = request.form['language']
        duration = request.form['duration']
        description = request.form['description']
        movie_poster = request.files['movie_poster']
        print(movie_poster.filename)
        if movie_poster is not None:
            movie_poster_name = save_movie_pic(movie_poster,name)
        else:
            movie_poster_name = 'default.jpg'

        update_request = requests.put(my_url,json={'name':name,'rating':rating,'language':language,'duration':duration,'description':description,'movie_poster':movie_poster_name})

        if update_request.status_code == 200:
            print('The update was successful','success')
            flash('The update was successful')
            return redirect(url_for('movie_management'))
        else:
            flash('Oops we encountered some error')
            return redirect(url_for('movie_management'))


@app.route('/delete_movie/<int:movie_id>',methods=['GET','POST'])
def delete_movie(movie_id):
    my_url = 'http://127.0.0.1:5000/api/movie_info/' + str(movie_id)

    delete_request = requests.delete(my_url)

    if delete_request.status_code == 200:
        flash('The delete was successfull')
        return redirect(url_for('movie_management'))
    else:
        flash('Oops we encountered some error')
        return redirect(url_for('movie_management'))

@app.route('/create_movie',methods=['GET','POST'])
def create_movie():
    if request.method == 'GET':
        return render_template('create_movie.html')
    
    if request.method == 'POST':
        my_url = 'http://127.0.0.1:5000/api/movie_info'
        name = request.form['name']
        rating = request.form['rating']
        language = request.form['language']
        duration = request.form['duration']
        description = request.form['description']
        movie_poster = request.files['movie_poster']
        print(name)
        if movie_poster != None:
            movie_poster_name = save_movie_pic(movie_poster,name)
        else:
            movie_poster_name = 'default.jpg'

        create_request = requests.post(my_url,json={'name':name,'rating':rating,'language':language,'duration':duration,'description':description,'movie_poster':movie_poster_name})

        if create_request.status_code == 200:
            flash('The movie was created successfully')
            return redirect(url_for('movie_management'))
        else:
            flash('Oops we encountered some error')
            return redirect(url_for('movie_management'))

@app.route('/update_show/<int:show_id>',methods=['GET','POST'])
def update_show(show_id):
    if request.method == 'GET':
        my_url = 'http://127.0.0.1:5000/api/show_info/' + str(show_id)
        show_request = requests.get(my_url)
        show_data = show_request.json()
        with Session(engine)  as session:
            available_movie_querry = text('select name from movie')
            available_venue_querry = text('select venue_name from venue')
            available_movie_result = session.execute(available_movie_querry)
            available_venue_result = session.execute(available_venue_querry)
            available_movies = available_movie_result.mappings().all()
            available_venues = available_venue_result.mappings().all()

        return render_template('update_show.html',show_data=show_data,show_id=show_id,available_movies=available_movies,available_venues=available_venues)
    
    if request.method == 'POST':
        my_url = 'http://127.0.0.1:5000/api/show_info/' + str(show_id)
        movie_name = request.form['movie_name']
        venue_name = request.form['venue_name']
        start_time = request.form['start_time']
        end_time = request.form['end_time']
        date = request.form['date']
        price = request.form['price']

        update_request = requests.put(my_url,json={'movie_name':movie_name,'venue_name':venue_name,'start_time':start_time,'end_time':end_time,'date':date,'price':price})

        if update_request.status_code == 200:
            flash('The update was successful')
            return redirect(url_for('show_management'))
        else:
            flash('Oops we encountered some error')
            return redirect(url_for('show_management'))


@app.route('/delete_show/<int:show_id>',methods=['GET','POST'])
def delete_show(show_id):
    my_url = 'http://127.0.0.1:5000/api/show_info/' + str(show_id)

    delete_request = requests.delete(my_url)

    if delete_request.status_code == 200:
        flash('The delete was successfull')
        return redirect(url_for('show_management'))
    else:
        flash('Oops we encountered some error')
        return redirect(url_for('show_management'))

@app.route('/create_show',methods=['GET','POST'])
def create_show():
    if request.method == 'GET':
        with Session(engine)  as session:
            available_movie_querry = text('select name from movie')
            available_venue_querry = text('select venue_name from venue')
            available_movie_result = session.execute(available_movie_querry)
            available_venue_result = session.execute(available_venue_querry)
            available_movies = available_movie_result.mappings().all()
            available_venues = available_venue_result.mappings().all()
            
            return render_template('create_show.html',available_movies=available_movies,available_venues=available_venues)
    
    if request.method == 'POST':
        my_url = 'http://127.0.0.1:5000/api/show_info'
        movie_name = request.form['movie_name']
        venue_name = request.form['venue_name']
        start_time = request.form['start_time']
        end_time = request.form['end_time']
        date = request.form['date']
        price = request.form['price']
        

        create_request = requests.post(my_url,json={'movie_name':movie_name,'venue_name':venue_name,'start_time':start_time,'end_time':end_time,'date':date,'price':price})

        if create_request.status_code == 200:
            flash('The update was successful')
            return redirect(url_for('show_management'))
        else:
            flash('Oops we encountered some error')
            return redirect(url_for('show_management'))

@app.route('/admin_login',methods=['GET','POST'])
def admin_login():
    if request.method == 'GET':
        return render_template('admin_login.html',error=None)

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['pwd']
        error = None

        if password == 'administrator1' and username == 'person1':
            return redirect(url_for('administrator'))
        if password == 'administrator2' and username == 'person2':
            return redirect(url_for('administrator'))
        else:
            error = 'Wrong Password or username'
            return render_template('admin_login.html',error = error)



@app.route('/administrator',methods=['GET','POST'])
def administrator():
    return render_template('administrator.html')






