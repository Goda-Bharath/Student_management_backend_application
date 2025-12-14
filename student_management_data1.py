class Student_data:
    instute_name = "Digital_link"
    
    def __init__(self,Student_id,student_name,student_email,student_number):
        self.student_id = Student_id
        self.student_name = student_name
        self.student_email = student_email
        self.student_number = student_number

        self.total_sesion_atteded = 0
        self.attednce_creatide = 0
        self.prefomance_creatids = 0
        self.final_creadtids = 0
        self.traning_rating = 0
        
    def My_student_info(self):
         print(f"Student ID:{self.student_id}")
         print(f"student_name:{self.student_name}")
        
    def My_student_comp_info(self):
         print(f"Student ID:{self.student_id}")
         print(f"Student name:{self.student_name}")
         print(f"student_email:{self.student_email}")
         print(f"student number:{self.student_number}")
         
    def session_creadits(self):
        total_sesion_atteded = int(input("Enter the sesson Attendence:"))
        self.total_sesion_atteded = total_sesion_atteded
        if total_sesion_atteded >= 30:
          self.attednce_creatide += 5
        elif total_sesion_atteded >= 20:
         self.attednce_creatide += 3
        else:
          self.attednce_creatide = 0
        return self.attednce_creatide

            
    def Prefomance_creatids(self,score_data):
        if score_data >= 85:
          self.prefomance_creatids += 5
        elif score_data >= 60:
           self.prefomance_creatids += 3
        else:
           self.prefomance_creatids = 0 
        return self.prefomance_creatids  
         
    def achivement_statues(self,):
        self.final_creadtids = self.session_creadits() + self.prefomance_creatids(90)
        if self.final_creadtids >= 10:
           print("Goott 🥇")
        elif self.final_creadtids >= 8:
           print("Got 🥈")
        else:
           print("got 🥉")

    def My_trining_rate(self):
       self.traning_rating = int(input("Enter the trainer rating:"))
       if self.traning_rating >= 5:
          return 5000
       else:
          return 0

