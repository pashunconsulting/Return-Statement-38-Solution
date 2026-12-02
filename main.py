def process_line (line):
    parts = line.split (',')
    single_result = {
        'year': int (parts [0]),
        'discipline': parts [1]. strip (),
        'country': parts [2]. strip (),
        'medal_type': parts [3]. strip (),
        'number_of_medals': int (parts [4])
    }
    return single_result

input_file = open ('clean_data/results.txt')
lines = input_file.readlines ()
input_file.close ()

results = []
for line in lines:
    single_result = process_line (line)
    results.append (single_result)

print (len (results))
print (results [0])
