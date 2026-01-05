email_path="python-works\\file_operations.py\\process_email\\emails.txt"
yahoo_path="python-works\\file_operations.py\\process_email\\yahoo.txt"
outlook_path="python-works\\file_operations.py\\process_email\\outlook.txt"
gmail_path="python-works\\file_operations.py\\process_email\\gmail.txt"
fr_email=open(email_path,"r")
fw_yahoo=open(yahoo_path,"w")
fw_outlook=open(outlook_path,"w")
fw_gmail=open(gmail_path,"w")
for line in fr_email:
    email=line.rstrip("\n")
    if email.endswith("@yahoo.com"):
        fw_yahoo.write(email+"\n")
    elif email.endswith("@gmail.com"):
        fw_gmail.write(email+"\n")
    elif email.endswith("@outlook.com"):
        fw_outlook.write(email+"\n")
print("prgrm ended")
