log_path="python-works\\file_operations.py\\process_log\\all_log.txt"
info_path="python-works\\file_operations.py\\process_log\\info_log.txt"
Warning_path="python-works\\file_operations.py\\process_log\\warning.txt"
error_path="python-works\\file_operations.py\\process_log\\error_log.txt"
fr_log=open(log_path,"r")
fw_info=open(info_path,"w")
fw_warning=open(Warning_path,"w")
fw_error=open(error_path,"w")
# for line in fr_log:
#     line=line.rstrip("\n")
#     if "ERROR" in line:
#         fw_error.write(line+"\n")
#     elif "WARNING" in line:
#         fw_warning.write(line+"\n")
#     elif "INFO" in line:
#         fw_info.write(line+"\n")
# print("prgrm ended")

for line in fr_log
