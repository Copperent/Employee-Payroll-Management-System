from tkinter import *
import pymysql
import datetime
from tkinter import messagebox
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors




class EmployeeSystem:
    def __init__(self,win):
        self.win = win
        self.win.title("Employee Payroll System")
        self.win.geometry("1350x700+0+0")
        self.win.config(bg="white")

        title1 = Label(self.win, text="Employee Payroll Management System", font=("arial",30,"bold"), bg="#1D1D1D", fg="#FFFFFF", anchor="w", padx=10)
        title1.place(x=0,y=0,relwidth=1)


        self.var_empId = StringVar()
        self.var_empDes = StringVar()
        self.var_empDob = StringVar()
        self.var_empName = StringVar()
        self.var_empDoj = StringVar()
        self.var_empAge = StringVar()
        self.var_empExp = StringVar()
        self.var_empGender = StringVar()
        self.var_empProof = StringVar()
        self.var_empEmail = StringVar()
        self.var_empContact = StringVar()
        self.var_empBranch = StringVar()
        self.var_empProfile = StringVar()
        self.var_empAdd = StringVar()
        















        Frame1 = Frame(self.win,bd=2,relief=RIDGE,bg="white")
        Frame1.place(x=10,y=65,width=750,height=620)
        title2 = Label(Frame1, text="Employee Details", font=("arial",20), bg="#5B5B5B", fg="#FFFFFF", anchor="center", padx=10)
        title2.place(x=0,y=0,relwidth=1)

        empId = Label(Frame1, text="Employee ID:", font=("arial",20), bg="white", fg="black")
        empId.place(x=10,y=70)
        self.entryEmpId = Entry(Frame1, font=("arial",15), textvariable=self.var_empId, bg="lightyellow", fg="black")
        self.entryEmpId.place(x=185,y=75)

        empSearch = Button(Frame1, text="Search", font=("arial",13,"bold"), bg="white", fg="black",command=self.searchCommand)
        empSearch.place(x=410,y=70)

        empDes = Label(Frame1, text="Designation:", font=("arial",15), bg="white", fg="black")
        empDes.place(x=10,y=120)
        self.entryEmpDes = Entry(Frame1, font=("arial",15), textvariable=self.var_empDes, bg="lightyellow", fg="black")
        self.entryEmpDes.place(x=130,y=125)

        empDob = Label(Frame1, text="D.O.B:", font=("arial",15), bg="white", fg="black")
        empDob.place(x=370,y=120)
        self.entryEmpDob = Entry(Frame1, font=("arial",15),textvariable=self.var_empDob, bg="lightyellow", fg="black")
        self.entryEmpDob.place(x=500,y=125)

        empName = Label(Frame1, text="Name:", font=("arial",15), bg="white", fg="black")
        empName.place(x=10,y=170)
        self.entryEmpName = Entry(Frame1, font=("arial",15),textvariable=self.var_empName, bg="lightyellow", fg="black")
        self.entryEmpName.place(x=130,y=175)

        empDoj = Label(Frame1, text="Joining Date:", font=("arial",15), bg="white", fg="black")
        empDoj.place(x=370,y=170)
        self.entryEmpDoj = Entry(Frame1, font=("arial",15),textvariable=self.var_empDoj, bg="lightyellow", fg="black")
        self.entryEmpDoj.place(x=500,y=175)

        empAge = Label(Frame1, text="Age:", font=("arial",15), bg="white", fg="black")
        empAge.place(x=10,y=220)
        self.entryEmpAge = Entry(Frame1, font=("arial",15),textvariable=self.var_empAge, bg="lightyellow", fg="black")
        self.entryEmpAge.place(x=130,y=225)

        empExp = Label(Frame1, text="Experience:", font=("arial",15), bg="white", fg="black")
        empExp.place(x=370,y=220)
        self.entryEmpExp = Entry(Frame1, font=("arial",15),textvariable=self.var_empExp, bg="lightyellow", fg="black")
        self.entryEmpExp.place(x=500,y=225)

        empGender = Label(Frame1, text="Gender:", font=("arial",15), bg="white", fg="black")
        empGender.place(x=10,y=270)
        self.entryEmpGender = Entry(Frame1, font=("arial",15),textvariable=self.var_empGender, bg="lightyellow", fg="black")
        self.entryEmpGender.place(x=130,y=275)

        empProof = Label(Frame1, text="ID Proof:", font=("arial",15), bg="white", fg="black")
        empProof.place(x=370,y=270)
        self.entryEmpProof = Entry(Frame1, font=("arial",15),textvariable=self.var_empProof, bg="lightyellow", fg="black")
        self.entryEmpProof.place(x=500,y=275)

        empEmail = Label(Frame1, text="Email ID:", font=("arial",15), bg="white", fg="black")
        empEmail.place(x=10,y=320)
        self.entryEmpEmail = Entry(Frame1, font=("arial",15),textvariable=self.var_empEmail, bg="lightyellow", fg="black")
        self.entryEmpEmail.place(x=130,y=325)

        empContact = Label(Frame1, text="Contact No.:", font=("arial",15), bg="white", fg="black")
        empContact.place(x=370,y=320)
        self.entryEmpContact = Entry(Frame1, font=("arial",15),textvariable=self.var_empContact, bg="lightyellow", fg="black")
        self.entryEmpContact.place(x=500,y=325)

        empBranch = Label(Frame1, text="Branch:", font=("arial",15), bg="white", fg="black")
        empBranch.place(x=10,y=370)
        self.entryEmpBranch = Entry(Frame1, font=("arial",15),textvariable=self.var_empBranch, bg="lightyellow", fg="black")
        self.entryEmpBranch.place(x=130,y=375)

        empProfile = Label(Frame1, text="Job Profile:", font=("arial",15), bg="white", fg="black")
        empProfile.place(x=370,y=370)
        self.entryEmpProfile = Entry(Frame1, font=("arial",15),textvariable=self.var_empProfile, bg="lightyellow", fg="black")
        self.entryEmpProfile.place(x=500,y=375)

        empAdd = Label(Frame1, text="Address:", font=("arial",15), bg="white", fg="black")
        empAdd.place(x=10,y=420)

        self.empAdd = Entry(Frame1, font=("arial",15), bg="lightyellow", fg="black")
        self.empAdd.place(x=130,y=425,width=594,height=150)




















        self.var_month = StringVar()
        self.var_year = StringVar()
        self.var_baseSal = StringVar()
        self.var_totalDays= StringVar()
        self.var_absent = StringVar()
        self.var_medical = StringVar()
        self.var_pf = StringVar()
        self.var_convence = StringVar()
        self.var_netSal = StringVar()


        Frame2 = Frame(self.win,bd=2,relief=RIDGE,bg="white")
        Frame2.place(x=770,y=65,width=570,height=300)

        title3 = Label(Frame2, text="Salary Details", font=("arial",20), bg="#5B5B5B", fg="#FFFFFF", anchor="center", padx=10)
        title3.place(x=0,y=0,relwidth=1)

        Month = Label(Frame2, text="Month:", font=("arial",15), bg="white", fg="black")
        Month.place(x=10,y=70)
        self.entryMonth = Entry(Frame2, font=("arial",15),textvariable=self.var_month, bg="lightyellow", fg="black")
        self.entryMonth.place(x=80,y=75,width=90)

        Year = Label(Frame2, text="Year:", font=("arial",15), bg="white", fg="black")
        Year.place(x=180,y=70)
        self.entryYear = Entry(Frame2, font=("arial",15),textvariable=self.var_year, bg="lightyellow", fg="black")
        self.entryYear.place(x=240,y=75,width=90)

        baseSal = Label(Frame2, text="Base Salary:", font=("arial",15), bg="white", fg="black")
        baseSal.place(x=340,y=70)
        self.entrybaseSal = Entry(Frame2, font=("arial",15),textvariable=self.var_baseSal, bg="lightyellow", fg="black")
        self.entrybaseSal.place(x=460,y=75,width=90)

        TotalDays = Label(Frame2, text="Total Days:", font=("arial",15), bg="white", fg="black")
        TotalDays.place(x=10,y=120)
        self.entryTotalDays = Entry(Frame2, font=("arial",15),textvariable=self.var_totalDays, bg="lightyellow", fg="black")
        self.entryTotalDays.place(x=140,y=125,width=120)

        Absent = Label(Frame2, text="Absent:", font=("arial",15), bg="white", fg="black")
        Absent.place(x=300,y=120)
        self.entryAbsent = Entry(Frame2, font=("arial",15),textvariable=self.var_absent, bg="lightyellow", fg="black")
        self.entryAbsent.place(x=405,y=125,width=120)

        Medical = Label(Frame2, text="Medical:", font=("arial",15), bg="white", fg="black")
        Medical.place(x=10,y=160)
        self.entryMedical = Entry(Frame2, font=("arial",15),textvariable=self.var_medical, bg="lightyellow", fg="black")
        self.entryMedical.place(x=140,y=165,width=120)

        pf = Label(Frame2, text="PF:", font=("arial",15), bg="white", fg="black")
        pf.place(x=300,y=160)
        self.entrypf = Entry(Frame2, font=("arial",15),textvariable=self.var_pf, bg="lightyellow", fg="black")
        self.entrypf.place(x=405,y=165,width=120)

        convence = Label(Frame2, text="Convence:", font=("arial",15), bg="white", fg="black")
        convence.place(x=10,y=200)
        self.entryconvence = Entry(Frame2, font=("arial",15),textvariable=self.var_convence, bg="lightyellow", fg="black")
        self.entryconvence.place(x=140,y=205,width=120)

        netSalary = Label(Frame2, text="Net Salary:", font=("arial",15), bg="white", fg="black")
        netSalary.place(x=300,y=200)
        self.entrynetSalary = Entry(Frame2, font=("arial",15),textvariable=self.var_netSal, bg="lightyellow", fg="black")
        self.entrynetSalary.place(x=405,y=205,width=120)

        calculate = Button(Frame2, text="Calculate",command=self.calculate, font=("arial",13,"bold"), bg="white", fg="black")
        calculate.place(x=100,y=250,width=100,height=35)

        clear = Button(Frame2, text="Clear", font=("arial",13,"bold"), bg="white", fg="black")
        clear.place(x=220,y=250,width=100,height=35)

        save = Button(Frame2, text="Save",command=self.calculateSalary,  font=("arial",13,"bold"), bg="white", fg="black")
        save.place(x=340,y=250,width=100,height=35)

        




        













        Frame3 = Frame(self.win, bd=2, relief=RIDGE, bg="white")
        Frame3.place(x=770, y=375, width=570, height=310)

        self.varText = StringVar()
        self.varOperator = ''

        def btnClick(num):
            self.varOperator = self.varOperator + str(num)
            self.varText.set(self.varOperator)

        def clear():
            self.varOperator = ''
            self.varText.set('')

        def result():
            try:
                res = str(eval(self.varOperator))
                self.varText.set(res)
                self.varOperator = ''
            except:
                self.varText.set("Error")
                self.varOperator = ''

        calFrame = Frame(Frame3, bg="white", bd=2, relief=RIDGE)
        calFrame.place(x=2, y=2, width=250, height=304)

        calResult = Entry(calFrame, bg="lightyellow", textvariable=self.varText, font=("times new roman", 20, "bold"))
        calResult.place(x=0, y=0, relwidth=1, height=40)

        btn7 = Button(calFrame, text="7", command=lambda: btnClick(7), font=("times new roman", 15, "bold"))
        btn7.place(x=0, y=42, width=62, height=65)

        btn8 = Button(calFrame, text="8", command=lambda: btnClick(8), font=("times new roman", 15, "bold"))
        btn8.place(x=62, y=42, width=62, height=65)

        btn9 = Button(calFrame, text="9", command=lambda: btnClick(9), font=("times new roman", 15, "bold"))
        btn9.place(x=124, y=42, width=62, height=65)

        btn_div = Button(calFrame, text="/", command=lambda: btnClick("/"), font=("times new roman", 15, "bold"))
        btn_div.place(x=186, y=42, width=62, height=65)

        btn4 = Button(calFrame, text="4", command=lambda: btnClick(4), font=("times new roman", 15, "bold"))
        btn4.place(x=0, y=107, width=62, height=65)

        btn5 = Button(calFrame, text="5", command=lambda: btnClick(5), font=("times new roman", 15, "bold"))
        btn5.place(x=62, y=107, width=62, height=65)

        btn6 = Button(calFrame, text="6", command=lambda: btnClick(6), font=("times new roman", 15, "bold"))
        btn6.place(x=124, y=107, width=62, height=65)

        btn_mul = Button(calFrame, text="*", command=lambda: btnClick("*"), font=("times new roman", 15, "bold"))
        btn_mul.place(x=186, y=107, width=62, height=65)

        btn1 = Button(calFrame, text="1", command=lambda: btnClick(1), font=("times new roman", 15, "bold"))
        btn1.place(x=0, y=172, width=62, height=65)

        btn2 = Button(calFrame, text="2", command=lambda: btnClick(2), font=("times new roman", 15, "bold"))
        btn2.place(x=62, y=172, width=62, height=65)

        btn3 = Button(calFrame, text="3", command=lambda: btnClick(3), font=("times new roman", 15, "bold"))
        btn3.place(x=124, y=172, width=62, height=65)

        btn_sub = Button(calFrame, text="-", command=lambda: btnClick("-"), font=("times new roman", 15, "bold"))
        btn_sub.place(x=186, y=172, width=62, height=65)

        btn0 = Button(calFrame, text="0", command=lambda: btnClick(0), font=("times new roman", 15, "bold"))
        btn0.place(x=0, y=237, width=62, height=65)

        btn_clear = Button(calFrame, text="C", command=clear, font=("times new roman", 15, "bold"))
        btn_clear.place(x=62, y=237, width=62, height=65)

        btn_equal = Button(calFrame, text="=", command=result, font=("times new roman", 15, "bold"))
        btn_equal.place(x=124, y=237, width=62, height=65)

        btn_add = Button(calFrame, text="+", command=lambda: btnClick("+"), font=("times new roman", 15, "bold"))
        btn_add.place(x=186, y=237, width=62, height=65)












        salFrame = Frame(Frame3, bg="white", bd=2, relief=RIDGE)
        salFrame.place(x=255, y=2, width=308, height=304)

        title4 = Label(salFrame, text="Salary Reciept", font=("arial",18), bg="#5B5B5B", fg="#FFFFFF", anchor="center", padx=10)
        title4.place(x=0, y=0, relwidth=1)

        preview_btn = Button(salFrame, text="Preview", command=self.preview_salary_receipt, font=("arial",13,"bold"), bg="white", fg="black")
        preview_btn.place(x=10, y=263, width=120, height=35)

        pdf_btn = Button(salFrame, text="Generate PDF", command=self.generate_salary_pdf, font=("arial",13,"bold"), bg="white", fg="black")
        pdf_btn.place(x=150, y=263, width=140, height=35)



        salFrame2 = Frame(salFrame, bg="white", bd=2, relief=RIDGE)
        salFrame2.place(x=0, y=30, relwidth=1, height=230)

        salScroll = Scrollbar(salFrame2, orient=VERTICAL)
        salScroll.pack(side=RIGHT, fill=Y)

        self.txtSal = Text(salFrame2, font=("arial",15), bg="lightyellow", yscrollcommand=salScroll.set)
        self.txtSal.pack(side=LEFT, fill=BOTH, expand=True)

        salScroll.config(command=self.txtSal.yview)

        # print_btn = Button(salFrame, text="Print", font=("arial",13,"bold"), bg="white", fg="black")
        # print_btn.place(x=200,y=263,width=100,height=35)

        self.check_connection()



    def calculateSalary(self):
        # self.var_empId.get()
        # self.var_empDes.get()
        # self.var_empDob.get()
        # self.var_empName.get()
        # self.var_empDoj.get()
        # self.var_empAge.get()
        # self.var_empExp.get()
        # self.var_empGender.get()
        # self.var_empProof.get()
        # self.var_empEmail.get()
        # self.var_empContact.get()
        # self.var_empBranch.get()
        # self.var_empProfile.get()
        # self.var_empAdd.get()


        # self.var_month.get()
        # self.var_year.get()
        # self.var_baseSal.get()
        # self.var_totalDays.get()
        # self.var_absent.get()
        # self.var_medical.get()
        # self.var_pf.get()
        # self.var_convence.get()
        # self.var_netSal.get()
        # self.empAdd.get('1.0',END)


        try:
            connect = pymysql.connect(host='localhost',user='root',password='',db='ems')
            cur = connect.cursor()
            cur.execute("select * from emp_salary where emp_id=%s",(self.var_empId.get()))
            row = cur.fetchone()
            
            if row!= None:
                messagebox.showerror("Error", "Employee ID is already registered, retry with another ID")
            else:
                cur.execute("insert into emp_salary values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                            (
                                self.var_empId.get(),
                                self.var_empDes.get(),
                                self.var_empName.get(), 
                                self.var_empAge.get(),
                                self.var_empGender.get(),
                                self.var_empEmail.get(),
                                self.var_empBranch.get(),
                                self.var_empDob.get(),
                                
                                self.var_empDoj.get(),
                                
                                self.var_empExp.get(),
                               
                                self.var_empProof.get(),
                                
                                self.var_empContact.get(),
                                
                                self.var_empProfile.get(),
                                self.empAdd.get('1.0',END),


                                self.var_month.get(),
                                self.var_year.get(),
                                self.var_baseSal.get(),
                                self.var_totalDays.get(),
                                self.var_medical.get(),
                                self.var_convence.get(),
                                self.var_absent.get(),
                                
                                self.var_pf.get(),
                                
                                self.var_netSal.get()
                                
                            )
                            )
                connect.commit()
                connect.close()
                messagebox.showinfo("Success","Employee Details added successfully")
                                


        except Exception as ex:
            messagebox.showerror("Error",f'Error due to {str(ex)}') 

        

    def calculate(self):
        try:
            if self.var_baseSal.get()=='' or self.var_totalDays.get()=='' or self.var_absent.get()=='':
                messagebox.showerror('Error','Base Salary, Total Days, and Absent fields are required')
                return

            per_day = int(self.var_baseSal.get()) / int(self.var_totalDays.get())
            work_day = int(self.var_totalDays.get()) - int(self.var_absent.get())
            sal_ = per_day * work_day
            deduct = int(self.var_medical.get() or 0) + int(self.var_pf.get() or 0)
            addition = int(self.var_convence.get() or 0)
            net_sal = sal_ - deduct + addition
            self.var_netSal.set(str(round(net_sal, 2)))

        except Exception as e:
            messagebox.showerror("Error", f"Something went wrong:\n{e}")

    def resetValues(self):
        self.entryEmpDes.delete(0, END)
        self.entryEmpDob.delete(0, END)
        self.entryEmpName.delete(0, END)
        self.entryEmpDoj.delete(0, END)
        self.entryEmpAge.delete(0, END)
        self.entryEmpExp.delete(0, END)
        self.entryEmpGender.delete(0, END)
        self.entryEmpProof.delete(0, END)
        self.entryEmpEmail.delete(0, END)
        self.entryEmpContact.delete(0, END)
        self.entryEmpBranch.delete(0, END)
        self.entryEmpProfile.delete(0, END)
        self.empAdd.delete(0, END)


    def setValues(self,record):
        self.entryEmpDes.insert(0,record[1])
        self.entryEmpDob.insert(0,record[2])
        self.entryEmpName.insert(0,record[3])
        self.entryEmpDoj.insert(0,record[4])
        self.entryEmpAge.insert(0,record[5])
        self.entryEmpExp.insert(0,record[6])
        self.entryEmpGender.insert(0,record[7])
        self.entryEmpProof.insert(0,record[8])
        self.entryEmpEmail.insert(0,record[9])
        self.entryEmpContact.insert(0,record[10])
        self.entryEmpBranch.insert(0,record[11])
        self.entryEmpProfile.insert(0,record[12])
        self.empAdd.insert(0,record[13])


    def searchCommand(self):
        empid = self.entryEmpId.get()
        self.resetValues()
        try:
            connect = pymysql.connect(host='localhost',user='root',password='',db='ems')
            cur = connect.cursor()
            cur.execute(f"select * from emp_salary where emp_id= {empid}")
            rows = cur.fetchall()
            record = rows[0]
            print(rows)
            self.setValues(record)

        except Exception as ex:
            messagebox.showerror("Error",f'Error due to {str(ex)}') 


    def check_connection(self):
        try:
            connect = pymysql.connect(host='localhost',user='root',password='',db='ems')
            cur = connect.cursor()
            cur.execute("select * from emp_salary")
            rows = cur.fetchall()
            # print(rows)

        except Exception as ex:
            messagebox.showerror("Error",f'Error due to {str(ex)}') 

    




    def preview_salary_receipt(self):
        try:
            self.txtSal.delete('1.0', END)
            if self.var_empId.get() == "":
                messagebox.showerror("Error", "Please enter Employee details first")
                return
            slip_text = f"""
    ABC Corporation Pvt. Ltd.
    Salary Slip - {self.var_month.get()} {self.var_year.get()}
    ---------------------------------------
    ID: {self.var_empId.get()}     Name: {self.var_empName.get()}
    Desg: {self.var_empDes.get()}  Branch: {self.var_empBranch.get()}
    ---------------------------------------
    Base Salary     : ₹ {self.var_baseSal.get()}
    Medical Deduct. : ₹ {self.var_medical.get()}
    PF Deduction    : ₹ {self.var_pf.get()}
    Convence Allow. : ₹ {self.var_convence.get()}
    ---------------------------------------
    Total Days: {self.var_totalDays.get()}   Absent: {self.var_absent.get()}
    Net Salary : ₹ {self.var_netSal.get()}
    ---------------------------------------
    Generated on {datetime.date.today().strftime('%d-%m-%Y')}
    Computer Generated Slip
            """
            self.txtSal.insert(END, slip_text.strip())
        except Exception as e:
            messagebox.showerror("Error", f"Failed to preview salary receipt:\n{e}")








    def generate_salary_pdf(self):
        try:
            if self.var_empId.get() == "":
                messagebox.showerror("Error", "Please enter Employee ID before generating PDF")
                return

            file_name = f"SalaryReceipt_{self.var_empId.get()}_{self.var_month.get()}_{self.var_year.get()}.pdf"
            c = canvas.Canvas(file_name, pagesize=A4)
            width, height = A4

            c.setFillColor(colors.darkblue)
            c.rect(0, height - 80, width, 80, stroke=0, fill=1)
            c.setFont("Helvetica-Bold", 20)
            c.setFillColor(colors.white)
            c.drawCentredString(width / 2, height - 50, "ABC Corporation Pvt. Ltd.")
            c.setFont("Helvetica", 10)
            c.drawCentredString(width / 2, height - 65, "123 Business Park, New Delhi | contact@abccorp.com | +91-9999999999")

            c.setFillColor(colors.black)
            c.setFont("Helvetica-Bold", 16)
            c.drawCentredString(width / 2, height - 110, "SALARY SLIP")
            c.setStrokeColor(colors.grey)
            c.line(40, height - 120, width - 40, height - 120)

            y = height - 150
            c.setFont("Helvetica-Bold", 13)
            c.drawString(40, y, "Employee Details")
            y -= 10
            c.line(40, y, 180, y)
            y -= 20
            c.setFont("Helvetica", 11)

            emp_details = [
                ("Employee ID", self.var_empId.get()),
                ("Name", self.var_empName.get()),
                ("Designation", self.var_empDes.get()),
                ("Branch", self.var_empBranch.get()),
                ("Email", self.var_empEmail.get()),
            ]

            for label, value in emp_details:
                c.drawString(50, y, f"{label}:")
                c.drawString(200, y, str(value))
                y -= 18

            y -= 15
            c.setFont("Helvetica-Bold", 13)
            c.drawString(40, y, "Earnings & Deductions")
            y -= 10
            c.line(40, y, 180, y)
            y -= 20
            c.setFont("Helvetica", 11)

            c.setFont("Helvetica-Bold", 11)
            c.drawString(50, y, "Description")
            c.drawString(250, y, "Amount (₹)")
            y -= 10
            c.line(40, y, width - 40, y)
            y -= 15
            c.setFont("Helvetica", 11)

            salary_data = [
                ("Base Salary", self.var_baseSal.get()),
                ("Medical Deduction", f"- {self.var_medical.get()}"),
                ("PF Deduction", f"- {self.var_pf.get()}"),
                ("Convence Allowance", self.var_convence.get()),
            ]

            for desc, amt in salary_data:
                c.drawString(50, y, desc)
                c.drawRightString(350, y, str(amt))
                y -= 18

            y -= 10
            c.line(40, y, width - 40, y)
            y -= 20

            c.setFont("Helvetica-Bold", 12)
            c.drawString(50, y, f"Month: {self.var_month.get()}   Year: {self.var_year.get()}")
            y -= 20
            c.drawString(50, y, f"Total Days: {self.var_totalDays.get()}   Absent: {self.var_absent.get()}")
            y -= 25

            c.setFillColor(colors.lightgrey)
            c.rect(40, y - 20, width - 80, 30, fill=1, stroke=0)
            c.setFillColor(colors.black)
            c.setFont("Helvetica-Bold", 13)
            c.drawString(50, y - 5, f"Net Salary: ₹ {self.var_netSal.get()}")

            footer_y = 70
            c.setStrokeColor(colors.grey)
            c.line(40, footer_y + 20, width - 40, footer_y + 20)
            c.setFont("Helvetica-Oblique", 10)
            c.drawCentredString(width / 2, footer_y, "This is a computer-generated salary receipt and does not require a signature.")
            c.drawCentredString(width / 2, footer_y - 12, f"Generated on: {datetime.date.today().strftime('%d-%m-%Y')}")

            c.save()
            messagebox.showinfo("Success", f"Salary receipt saved successfully as {file_name}")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate PDF:\n{e}")

win = Tk()
obj = EmployeeSystem(win)
win.mainloop()
