class SyncResult:


    def __init__(self):

        self.read_count = 0

        self.write_count = 0

        self.status = "RUNNING"



    def success(self):

        self.status = "SUCCESS"



    def fail(self):

        self.status = "FAILED"



    def show(self):

        return {

            "read_count": self.read_count,

            "write_count": self.write_count,

            "status": self.status

        }