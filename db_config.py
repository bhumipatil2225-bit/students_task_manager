import mysql.connector

def get_database_connection():
    connection = mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="2AMmFqN31VBgKEV.root",
        password="l6I36iBilZdRfNF6",
        database="students_task_manager",
        port=4000
    )
    return connection