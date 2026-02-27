# import record
from datetime import date
from record import record

class task(record):
    assigned : str
    dueby : str = None

    def __init__(self, subject, desciption, assigned=None, recordType="task"):
        super().__init__(subject, desciption, recordType)
        self.assigned = assigned
        self.dueby = date.today().strftime("%m-%d-%Y")

    def getData(self) -> list:
        return super().getData() + [self.assigned, self.dueby]

    # def getDataDic(self):
    #     return self.__dict__



if __name__ == "__main__":
    newTask = task("test", "this is a test in the task class", "chris")
    print(newTask.getData())
    newTask.setPrintedTrue()
    print(newTask.getData())
    print(newTask.getDataDic())


