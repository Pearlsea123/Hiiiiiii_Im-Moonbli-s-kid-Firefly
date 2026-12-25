#==================================== Leafpool's Add the seeds ====================================
print("==================================== Leafpool's Add the seeds ====================================")

class Leafpool:
    def SumSeeds(self, num, goal):
        Seeds= {}
        for i, Leafpaw in enumerate(num):
            if goal - Leafpaw in Seeds:
                return(Seeds[goal-Leafpaw], i)
            Seeds[Leafpaw]= i

Leafkit= int(input("Enter the value you seek to find, Leafpool - Starclan: "))
print("index1=%d, index2= %d" % Leafpool().SumSeeds([10, 20, 30, 40, 50, 60, 70, 80, 90, 100], Leafkit))