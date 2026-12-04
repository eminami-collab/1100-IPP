import sys

for ciag in sys.argv[1:]:
    suma = 0
    if ciag.isdigit():   
        for cyfra in ciag:
            suma = suma + int (cyfra)
        print(suma)
    else:
        print(f'{ciag}: not a intiger')
