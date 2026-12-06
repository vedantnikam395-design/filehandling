import csv as c
from asyncio.windows_events import NULL


# with open('empsal_part_buck.csv') as op:  # reading file LISTofLIST
#     data = list(c.reader(op))
#     for i in data[1:]:
#         print(i)

# with open('empsal_part_buck.csv') as op: #reading file as LISTofDICT
#     data = list(c.DictReader(op))
#     for i in data:
#         print(i)

# with open('newCSV_for_writing.csv','w',newline='') as op:  # writing in file as LISTofLIST
#     cw = c.writer(op)
#     cw.writerow(['EmployeeID','EmployeeNAME','EmployeeDEPT'])
#     with open('empsal_part_buck.csv') as wtr:              # we picked data from one file and dropped in new file
#         sourcedata = list(c.reader(wtr))
#         cw.writerows([ [i[0],i[1],i[-1]] for i in sourcedata[1:] ])

# with open('newCSV_for_writing.csv','w',newline='') as op:   # writing in file as LISTofDICT
#     csvw = c.DictWriter(op,fieldnames=['EmployeeID','EmployeeNAME','EmployeeDEPT'])
#     csvw.writeheader()
#     with open('empsal_part_buck.csv') as wtr:               # we picked data from one file and dropped in new file
#         source = list(c.DictReader(wtr))
#         csvw.writerows([{'EmployeeID' : i['empid'],
#                         'EmployeeNAME' : i['empname'],
#                         'EmployeeDEPT' : i['dept']}  for i in source])

#ASSIGNMENT 4
data = list()
files = dict()

def readit(csvfile):
    global data
    global files
    with open(csvfile,'r') as op:
        data = list(c.DictReader(op))
        files = { i['dept'] : i['dept']+'.csv' for i in data if i['dept'] not in files}

def writeit():
    global data
    global files
    fn = list(data[21].keys())
    for fh in files:               # writing headers to prevent repeating
        with open('1'+files[fh], 'w', newline='') as op:
            wtr = c.DictWriter(op, fieldnames= fn)
            wtr.writeheader()

    for row in data:               # data entry
        with open('1'+files[row['dept']] , 'a', newline='') as op:
            wtr = c.DictWriter(op,fieldnames=data[0])
            wtr.writerow(row)

def main():
    readit('empsal_part_buck.csv')
    writeit()

if __name__ == '__main__':
    main()

# # ASSIGNMENT by Gemini
#
# def readit(filename):
#     data = list()
#     with open(filename) as op:
#         data = list(c.DictReader(op))
#     return data
#
# def writeinit(data):
#     fp = ['EmployeeID','Name','Department','TotalPay']
#     with open('employees_raw_eligible.csv','w',newline='') as op:   # write HEADER
#         wtr = c.DictWriter(op,fieldnames=fp)
#         wtr.writeheader()
#
#     for row in data:
#         if row['status'].lower() == 'active' and row['salary'] != '':
#             with open('employees_raw_eligible.csv','a',newline='') as op:
#                 wtr = c.DictWriter(op,fieldnames=fp)
#                 basesal = int(row['salary'].replace(',', ''))
#                 wtr.writerow({'EmployeeID' : row['emp_id'] , 'Name' :  (row['full_name'].strip().title()),
#                          'Department' : row['dept'] , 'TotalPay' :  round(basesal + (basesal*0.10)) })
#
# def main():
#     data = readit('employees_raw.csv')
#     writeinit(data)
#
# if __name__ == '__main__':
#     main()