from record import record

class note(record):

    def __init__(self, subject, desciption, assigned=None, recordType="note"):
        super().__init__(subject, desciption, recordType)



if __name__ == "__main__":
    newNote = note("test", "this is a test in the task class")
    print(newNote.getData())
    newNote.setPrintedTrue()
    print(newNote.getData())
