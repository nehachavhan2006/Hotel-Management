from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import mysql.connector

class RoomBooking:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1295x550+230+220")

        #================ Variables ================
        self.var_contact = StringVar()
        self.var_checkin = StringVar()
        self.var_checkout = StringVar()
        self.var_roomtype = StringVar()
        self.var_roomavailble = StringVar()
        self.var_meal = StringVar()
        self.var_no_of_days = StringVar()
        self.var_tax = StringVar()
        self.var_subtotal = StringVar()
        self.var_total = StringVar()
        self.var_search = StringVar()

        #-------------- Title -----------------
        lbl_title = Label(self.root, text="ROOM BOOKING DETAILS",
                          font=("times new roman", 18, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=0, width=1295, height=50)

        #--------------- Logo -----------------
        img2 = Image.open(r"C:\Users\Neha\OneDrive\Desktop\HotelWebsite\logo.png")
        img2 = img2.resize((100, 40), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        lblimg = Label(self.root, image=self.photoimg2, bd=0, relief=RIDGE)
        lblimg.place(x=5, y=2, width=100, height=40)

        img4 = Image.open(r"C:\Users\Neha\OneDrive\Desktop\HotelWebsite\bed.avif")
        img4 = img4.resize((520, 200), Image.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)
        lblimg = Label(self.root, image=self.photoimg4, bd=4, relief=RIDGE)
        lblimg.place(x=760, y=55, width=520, height=200)

        #================ Label Frame =================
        labelframeleft = LabelFrame(self.root, bd=2, relief=RIDGE,
                                    text="Room Booking Details",
                                    font=("times new roman", 12, "bold"),
                                    padx=2, pady=2)
        labelframeleft.place(x=5, y=50, width=425, height=470)

        #------------------- Customer Contact ----------
        lbl_cust_contact = Label(labelframeleft, text="Customer Contact", font=("arial", 12, "bold"))
        lbl_cust_contact.grid(row=0, column=0, sticky=W, padx=2, pady=6)
        self.entry_ref = ttk.Entry(labelframeleft, width=29, textvariable=self.var_contact, font=("arial", 13, "bold"))
        self.entry_ref.grid(row=0, column=1)

        # Fetch Data Button
        btnFetchData = Button(labelframeleft, text="Fetch Data", font=("arial", 8, "bold"),
                              bg="black", fg="gold", width=8, command=self.Fetch_contact)
        btnFetchData.place(x=347, y=4)

        #------------------- Check-in Date -------------
        lbl_check_in_date = Label(labelframeleft, text="Check-in Date", font=("arial", 12, "bold"))
        lbl_check_in_date.grid(row=1, column=0, sticky=W)
        self.txt_check_in_date = ttk.Entry(labelframeleft, textvariable=self.var_checkin, font=("arial", 13, "bold"), width=29)
        self.txt_check_in_date.grid(row=1, column=1)

        #------------------- Check-out Date ------------
        lbl_check_out = Label(labelframeleft, text="Check-out Date", font=("arial", 12, "bold"))
        lbl_check_out.grid(row=2, column=0, sticky=W)
        self.txt_check_out = ttk.Entry(labelframeleft, textvariable=self.var_checkout, font=("arial", 13, "bold"), width=29)
        self.txt_check_out.grid(row=2, column=1)

        #------------------- Room Type -----------------
        lbl_room_type = Label(labelframeleft, text="Room Type", font=("arial", 12, "bold"))
        lbl_room_type.grid(row=3, column=0, sticky=W)
        self.combo_room_type = ttk.Combobox(labelframeleft, textvariable=self.var_roomtype,
                                            font=("arial", 12, "bold"), width=27, state="readonly")
        self.combo_room_type["value"] = ("Single", "Double", "Luxury")
        self.combo_room_type.current(0)
        self.combo_room_type.grid(row=3, column=1)

        #------------------- Available Room ------------
        lbl_room_available = Label(labelframeleft, text="Available Room", font=("arial", 12, "bold"))
        lbl_room_available.grid(row=4, column=0, sticky=W)

        conn = mysql.connector.connect(host="localhost", username="root",
                                       password="Nehachavhan@21", database="hotel_management")
        my_cursor = conn.cursor()
        my_cursor.execute("SELECT RoomNo FROM details")
        ide = my_cursor.fetchall()
        conn.close()

        self.combo_roomNo = ttk.Combobox(labelframeleft, textvariable=self.var_roomavailble,
                                         font=("arial", 12, "bold"), width=27, state="readonly")
        self.combo_roomNo["value"] = ("1001","1002","1003","2001","2002","2003")
        if ide:
            self.combo_roomNo.current(0)
        self.combo_roomNo.grid(row=4, column=1)

        #------------------- Meal ----------------------
        lbl_meal = Label(labelframeleft, text="Meal", font=("arial", 12, "bold"))
        lbl_meal.grid(row=5, column=0, sticky=W)
        self.txt_meal = ttk.Entry(labelframeleft, textvariable=self.var_meal,
                                  font=("arial", 13, "bold"), width=29)
        self.txt_meal.grid(row=5, column=1)

        #------------------- No. of Days ---------------
        lbl_no_of_days = Label(labelframeleft, text="No. of Days", font=("arial", 12, "bold"))
        lbl_no_of_days.grid(row=6, column=0, sticky=W)
        self.txt_no_of_days = ttk.Entry(labelframeleft, textvariable=self.var_no_of_days,
                                        font=("arial", 13, "bold"), width=29)
        self.txt_no_of_days.grid(row=6, column=1)

        #------------------- Tax/Subtotal/Total --------
        lbl_tax = Label(labelframeleft, text="Tax", font=("arial", 12, "bold"))
        lbl_tax.grid(row=7, column=0, sticky=W)
        self.txt_tax = ttk.Entry(labelframeleft, textvariable=self.var_tax,
                                 font=("arial", 13, "bold"), width=29, state="readonly")
        self.txt_tax.grid(row=7, column=1)

        lbl_subtotal = Label(labelframeleft, text="Sub Total", font=("arial", 12, "bold"))
        lbl_subtotal.grid(row=8, column=0, sticky=W)
        self.txt_subtotal = ttk.Entry(labelframeleft, textvariable=self.var_subtotal,
                                      font=("arial", 13, "bold"), width=29, state="readonly")
        self.txt_subtotal.grid(row=8, column=1)

        lbl_total = Label(labelframeleft, text="Total Cost", font=("arial", 12, "bold"))
        lbl_total.grid(row=9, column=0, sticky=W)
        self.txt_total = ttk.Entry(labelframeleft, textvariable=self.var_total,
                                   font=("arial", 13, "bold"), width=29, state="readonly")
        self.txt_total.grid(row=9, column=1)

        #============== Bill Button ==================
        btnBill = Button(labelframeleft, text="Calculate Bill", font=("arial", 11, "bold"),
                         bg="black", fg="gold", width=20, command=self.total_bill)
        btnBill.place(x=120, y=380)

        #============== Buttons Frame ================
        btn_frame = Frame(labelframeleft, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=420, width=412, height=40)

        Button(btn_frame, text="Add", command=self.add_data, font=("arial", 11, "bold"),
               bg="black", fg="gold", width=10).grid(row=0, column=0, padx=1)
        Button(btn_frame, text="Update", command=self.update, font=("arial", 11, "bold"),
               bg="black", fg="gold", width=10).grid(row=0, column=1, padx=1)
        Button(btn_frame, text="Delete", command=self.mdelete, font=("arial", 11, "bold"),
               bg="black", fg="gold", width=10).grid(row=0, column=2, padx=1)
        Button(btn_frame, text="Reset", command=self.reset, font=("arial", 11, "bold"),
               bg="black", fg="gold", width=10).grid(row=0, column=3, padx=1)

        #================== Table Frame ====================
        Table_Frame = LabelFrame(self.root, bd=2, relief=RIDGE,
                                 text="View Details And Search System",
                                 font=("arial", 12, "bold"))
        Table_Frame.place(x=435, y=280, width=860, height=260)

        lblSearchBy = Label(Table_Frame, font=("arial", 12, "bold"),
                            text="Search By:", bg="red", fg="white")
        lblSearchBy.grid(row=0, column=0, sticky=W)

        self.combo_Search = ttk.Combobox(Table_Frame, font=("arial", 12, "bold"),
                                         width=15, state="readonly")
        self.combo_Search["value"] = ("Contact", "Room")
        self.combo_Search.current(0)
        self.combo_Search.grid(row=0, column=1, padx=2)

        txtSearch = ttk.Entry(Table_Frame, textvariable=self.var_search,
                              font=("arial", 13, "bold"), width=24)
        txtSearch.grid(row=0, column=2, padx=2)

        Button(Table_Frame, text="Search", command=self.search_data,
               font=("arial", 11, "bold"), bg="black", fg="gold", width=10).grid(row=0, column=3, padx=1)
        Button(Table_Frame, text="Show All", command=self.fetch_data,
               font=("arial", 11, "bold"), bg="black", fg="gold", width=10).grid(row=0, column=4, padx=1)

        #================ Table =================
        details_table = Frame(Table_Frame, bd=2, relief=RIDGE)
        details_table.place(x=0, y=50, width=860, height=180)

        scroll_x = ttk.Scrollbar(details_table, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(details_table, orient=VERTICAL)
        self.room_table = ttk.Treeview(details_table,
                                       columns=("Contact", "check_in", "check_out", "roomtype", "roomavailable", "meal", "noOfdays"),
                                       xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.room_table.xview)
        scroll_y.config(command=self.room_table.yview)

        for col in ("Contact", "check_in", "check_out", "roomtype", "roomavailable", "meal", "noOfdays"):
            self.room_table.heading(col, text=col)
            self.room_table.column(col, width=100)
        self.room_table["show"] = "headings"
        self.room_table.pack(fill=BOTH, expand=1)
        self.room_table.bind("<ButtonRelease-1>", self.get_cursor)
        self.fetch_data()

    #================ CRUD =================
    def add_data(self):
        if self.var_contact.get() == "" or self.var_checkin.get() == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
            return
        try:
            conn = mysql.connector.connect(host="localhost", username="root",
                                           password="Nehachavhan@21", database="hotel_management")
            my_cursor = conn.cursor()
            my_cursor.execute("""INSERT INTO room (Contact, check_in, check_out, roomtype, roomavailable, meal, noOfdays)
                                VALUES (%s,%s,%s,%s,%s,%s,%s)""",
                              (self.var_contact.get(), self.var_checkin.get(), self.var_checkout.get(),
                               self.var_roomtype.get(), self.var_roomavailble.get(),
                               self.var_meal.get(), self.var_no_of_days.get()))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Success", "Customer added successfully", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"Something went wrong: {str(es)}", parent=self.root)

    def update(self):
        try:
            conn = mysql.connector.connect(host="localhost", username="root",
                                           password="Nehachavhan@21", database="hotel_management")
            my_cursor = conn.cursor()
            my_cursor.execute("""UPDATE room SET check_in=%s, check_out=%s, roomtype=%s,
                               roomavailable=%s, meal=%s, noOfdays=%s WHERE Contact=%s""",
                              (self.var_checkin.get(), self.var_checkout.get(), self.var_roomtype.get(),
                               self.var_roomavailble.get(), self.var_meal.get(),
                               self.var_no_of_days.get(), self.var_contact.get()))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Updated", "Record updated successfully", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", str(es), parent=self.root)

    def mdelete(self):
        mdelete = messagebox.askyesno("Hotel Management System", "Do you want to delete this record?", parent=self.root)
        if mdelete:
            conn = mysql.connector.connect(host="localhost", username="root",
                                           password="Nehachavhan@21", database="hotel_management")
            my_cursor = conn.cursor()
            query = "DELETE FROM room WHERE Contact=%s"
            value = (self.var_contact.get(),)
            my_cursor.execute(query, value)
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Deleted", "Record deleted successfully", parent=self.root)

    #================ Reset & Fetch =================
    def reset(self):
        for var in [self.var_contact, self.var_checkin, self.var_checkout, self.var_roomtype,
                    self.var_roomavailble, self.var_meal, self.var_no_of_days,
                    self.var_tax, self.var_subtotal, self.var_total]:
            var.set("")

    def fetch_data(self):
        conn = mysql.connector.connect(host="localhost", username="root",
                                       password="Nehachavhan@21", database="hotel_management")
        my_cursor = conn.cursor()
        my_cursor.execute("SELECT * FROM room")
        rows = my_cursor.fetchall()
        self.room_table.delete(*self.room_table.get_children())
        for row in rows:
            self.room_table.insert("", END, values=row)
        conn.close()

    #================ Cursor, Search, Bill =================
    def get_cursor(self, event=""):
        cursor_row = self.room_table.focus()
        content = self.room_table.item(cursor_row)
        row = content["values"]
        if row:
            self.var_contact.set(row[0])
            self.var_checkin.set(row[1])
            self.var_checkout.set(row[2])
            self.var_roomtype.set(row[3])
            self.var_roomavailble.set(row[4])
            self.var_meal.set(row[5])
            self.var_no_of_days.set(row[6])

    def total_bill(self):
        try:
            days = int(self.var_no_of_days.get())
            rate = 1500 if self.var_roomtype.get() == "Single" else 2500 if self.var_roomtype.get() == "Double" else 4000
            subtotal = days * rate
            tax = subtotal * 0.1
            total = subtotal + tax
            self.var_subtotal.set(f"₹{subtotal}")
            self.var_tax.set(f"₹{tax}")
            self.var_total.set(f"₹{total}")
        except:
            messagebox.showerror("Error", "Enter valid No. of days", parent=self.root)

    def search_data(self):
        conn = mysql.connector.connect(host="localhost", username="root",
                                       password="Nehachavhan@21", database="hotel_management")
        my_cursor = conn.cursor()
        field = "Contact" if self.combo_Search.get() == "Contact" else "roomtype"
        my_cursor.execute(f"SELECT * FROM room WHERE {field} LIKE %s", ('%' + self.var_search.get() + '%',))
        rows = my_cursor.fetchall()
        self.room_table.delete(*self.room_table.get_children())
        for row in rows:
            self.room_table.insert("", END, values=row)
        conn.close()

    def Fetch_contact(self):
        if not self.var_contact.get():
            messagebox.showerror("Error", "Please enter Contact Number", parent=self.root)
            return
        try:
            conn = mysql.connector.connect(host="localhost", username="root",
                                           password="Nehachavhan@21", database="hotel_management")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT Name, Gender, Email, Nationality, Address FROM customer WHERE Mobile=%s",
                              (self.var_contact.get(),))
            row = my_cursor.fetchone()
            if not row:
                messagebox.showerror("Error", "Customer not found", parent=self.root)
            else:
                showDataFrame = Frame(self.root, bd=4, relief=RIDGE, padx=2)
                showDataFrame.place(x=450, y=55, width=300, height=180)
                for i, field in enumerate(["Name", "Gender", "Email", "Nationality", "Address"]):
                    Label(showDataFrame, text=f"{field}:", font=("arial", 12, "bold")).place(x=0, y=i*30)
                    Label(showDataFrame, text=row[i], font=("arial", 12, "bold")).place(x=100, y=i*30)
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", str(es), parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = RoomBooking(root)
    root.mainloop()
