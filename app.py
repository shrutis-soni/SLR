from tkinter import *
import joblib 

model= joblib.load("SLR.joblib")

def predict():
    year=float(input_entry.get())
    result=model.predict([[year]])
    output_la.config(text=f"predicted salary={str(result)[1:9]}") 
    
app=Tk()
app.geometry("900x600+100+20")
app.config(bg="black")
app.title("simple linear regression")



heading= Label(app,text="SIMPLE LINEAR REGRESSION",font="robot 18 bold",fg="white",bg="black")
heading.pack(fill="x",pady=20)

input_label= Label(app,text="ENTER YOUR YEAR EXPERIENCE :",font="robot 18 bold",bg="black")
input_label.pack(pady=20)

input_entry=Entry(app,font="arial 16 bold")
input_entry.pack(pady=20)

btn=Button(app,text="PREDICT",font ="robot 18 bold",fg="yellow",bg="blue",bd=8,command=predict)
btn.pack(pady=20)

output_la=Label(app,font="arial 16 bold",fg="white",bg="black")
output_la.pack(pady=30)


app.mainloop()
