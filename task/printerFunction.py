import subprocess

exePath = "C:/Users/2713c/source/repos/printer_API/printer_API/bin/x64/Release/printer_API.exe"

# recordType = "TASK"
# subject = "Test"
# description = "this is a test"
# date = "test"
# assigned ="test"
# id = "0"
# commands = [exePath, recordType, subject, description, date, assigned, id]

def printRecord(recordType="DATA", subject="NA", description="No Description", date="No Data", assigned="NA", id=0):
    try:
        commands = [exePath, recordType, subject, description, date, assigned, str(id)]
        process = subprocess.run(commands, capture_output=True, text=True,timeout=5)
        # status = process.stdout
        # statuserror = process.stderr
        returncode = process.returncode
        # print(status)
        # print(statuserror)
        # print(returncode)
        return returncode
    except Exception:
        print(Exception)
        return 4


    # success should be returned from the subprocess

if __name__ == "__main__":
    print(printRecord(recordType="", subject="", description="", assigned="", id=0))