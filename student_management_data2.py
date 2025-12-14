from student_management_data1 import Student_data as kl

class tranier:
    def __init__(self,tranier_id,tranier_name):
        self.tranier_id = tranier_id
        self.tranier_name = tranier_name
        
        self.total_session_taken = 0
        self.pymant_for_session = 0
        self.traning_bouns = 0
        self.total_paymant = 0
    
    def my_tranier_info(self):
        print(f"Traniner id: {self.tranier_id}")
        print(f"Traniner_name: {self.tranier_name}")
        
    def session_payment_cal(self):
        self.total_session_taken = int(input("Enter the session taken"))
        pay_for_session = 2000
        self.pymant_for_session = self.total_session_taken * pay_for_session


