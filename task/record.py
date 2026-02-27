from datetime import date

class record:
    subject : str
    description : str
    printed : bool = False
    recordType : str = None
    date : str

    def __init__(self, subject, description, recordType="record"):
        self.subject = subject
        self.description = description
        self.recordType = recordType
        self.date = date.today().strftime("%A %B %d %Y")
        # self.date = date.today()


    def getDataDic(self):
        return self.__dict__

    def getData(self) -> list:

        return [self.subject, self.description, self.printed, self.recordType, self.date]
    
    def setPrintedTrue(self):
        self.printed = True
    


if __name__ == "__main__":
    newRecord = record("test", "this is a test")
    print(newRecord.getData())
    newRecord.setPrintedTrue()
    print(newRecord.getData())
    print(newRecord.getDataDic())