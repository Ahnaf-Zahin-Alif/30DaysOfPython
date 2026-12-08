from collections import Counter

# class Statistics:
#     def __init__(self , data):
#         self.data = data
        
        
#     def count(self):
#         return len(self.data)        
        
        
#     def sum(self):
#         return sum(self.data)     
        
#     def min(self):
#         return min(self.data)        
        
#     def max(self):
#         return max(self.data)    
        
#     def range(self):
#         return self.max() - self.min()    
        
#     def mean(self):
#         return self.sum() / self.count()    
        
#     def median(self):
#         sorted_data = sorted(self.data)    
#         n = self.count()
#         mid = n // 2
        
#         if n % 2 == 1:
#             return sorted_data[mid]
#         else:
#             return (sorted_data[mid-1] + sorted_data[mid]) /2
        
#     def mode(self):
#         value , count = Counter(self.data).most_common(1)[0]    
#         return {'mode': value , 'count': count}
        
        
#     def var(self):   
#         total = 0 
#         mu = self.mean()
#         n = self.count()
        
#         for x in self.data:
#             total = total + ((x - mu) ** 2)
            
#         return total / n
#     def std(self):
        
#         return self.var() ** 0.5    
        
#     def freq_dist(self):
#        total = self.count() 
#        return [
#            ((count / total) * 100 , value)
#            for value , count in Counter(self.data).most_common()
#        ] 
        
# ages = [31, 26, 34, 37, 27, 26, 32, 32, 26, 27, 27, 24, 32, 33, 27, 25, 26, 38, 37, 31, 34, 24, 33, 29, 26]
# data = Statistics(ages)

# print("Count:", data.count())
# print("Sum:", data.sum())
# print("Min:", data.min())
# print("Max:", data.max())
# print("Range:", data.range())
# print("Mean:", data.mean())
# print("Median:", data.median())
# print("Mode:", data.mode())
# print("Standard Deviation:", data.std())
# print("Variance:", data.var())
# print("Frequency Distribution:", data.freq_dist())        
        
        
        
        
class PersonAccount:
    def __init__(self , firstname , lastname):
             self.firstname = firstname
             self.lastname = lastname
             self.incomes = []
             self.expenses = []
        
        
    def add_income(self , amount , description):
            self.incomes.append((amount , description))
        
        
    def total_income(self):     
        total = 0
        for amount , description in self.incomes:
            total += amount

        return total
        
        
    def add_expense(self , amount , description):
        self.expenses.append((amount , description))        
        
                
    def total_expense(self):    
        total = 0
        for amount , description in self.expenses:
            total += amount
            
        return total
        
    def account_balance(self):
        return  self.total_income() - self.total_expense()
        
        
    def account_info(self):
        return(
            f"Firstname: {self.firstname}\nLastname: {self.lastname}\nAccount Balance: {self.account_balance()}"
        )
        
        
person = PersonAccount('Ahnaf' , 'Zahin')       
person.add_income(20000 , 'Salary')        
person.add_expense(12200 , 'Rent')        
        
print(person.account_info())        