score = int(input('Enter Your Score: '))

if score <= 50 and score >= 41:
    
    print(f""" Your score is {score}. \n Grade A """)
       
elif score <= 40 and score >= 31:
    
    print(f""" Your score is {score}. \n Grade B """)
       
elif score <= 30 and score >= 21:
    
    print(f""" Your score is {score}. \n Grade C """)
    
elif score <= 20 and score >= 1:
    
    print(f""" Your score is {score}. \n Failed """)   
       
elif score > 50:
    
    print('Sorrey! Please enter valid score. Try again')
    