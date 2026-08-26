class Agent:
    def __init__(self , name , age , gender , height , hair_color , hair_length, national_id):
        self.name = name    
        self._age = age 
        self.gender = gender
        self.height = height
        self.hair_color = hair_color
        self.hair_length = hair_length
        self.__national_id = national_id

    def get_national_id(self):
        return self.__national_id

    def set_national_id(self, new_id):
        self.__national_id = new_id

Ali = Agent("Ali", 30, "Male", 180, "Black", "Short", "123456789")        

print(Ali.get_national_id())